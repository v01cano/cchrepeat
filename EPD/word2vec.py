from tqdm import tqdm
import psycopg2
from gensim.models import Word2Vec
from gensim.models.callbacks import CallbackAny2Vec
from datetime import datetime
import config

# configuration
HOST = config.DATABASE_DEFAULT_CONFIG['host']
PORT = config.DATABASE_DEFAULT_CONFIG['port']
user = config.DATABASE_DEFAULT_CONFIG['user']
password = config.DATABASE_DEFAULT_CONFIG['password']
cli_args = config.get_runtime_required_args()
dbname = cli_args.dataset

def datetime_to_ns_time_US(time_str):
    dt = datetime.strptime(time_str, '%Y-%m-%d %H:%M:%S')  
    return int(dt.timestamp() * 1e9)

class EpochSaver(CallbackAny2Vec):
    '''Callback to save model after each epoch.'''

    def __init__(self):
        self.epoch = 0

    def on_epoch_end(self, model):
        # model.save(f'./result/{model_name}')
        model.save(config.get_w2v_model_path(cli_args))
        print(f"Epoch {self.epoch} completed. Loss: {model.get_latest_training_loss()}")
        self.epoch += 1

def add_node_properties(nodes, node_id, properties):
    if node_id not in nodes:
        nodes[node_id] = []
    nodes[node_id].extend(properties)

def get_phrases(cur, day, nodeid2msg, nodes):
    if "optc" in dbname:
        time_prefix = '2019-09-'
    elif "e3" in dbname:
        time_prefix = '2018-04-'
    elif "e5" in dbname:
        time_prefix = '2019-05-'
    start_timestamp = datetime_to_ns_time_US(f'{time_prefix}{day} 00:00:00')  
    end_timestamp = datetime_to_ns_time_US(f'{time_prefix}{day+1} 00:00:00')
    sql = """  
    select * from event_table  
    where timestamp_rec>='%s' and timestamp_rec<'%s'
    ORDER BY timestamp_rec;  
    """ % (start_timestamp, end_timestamp)
    cur.execute(sql)
    events = cur.fetchall()
    sentences = []
    for (src_node, src_index_id, operation, dst_node, dst_index_id, event_uuid, timestamp_rec, _id) in tqdm(events):
        properties = [nodeid2msg[int(src_index_id)][1], str(operation), nodeid2msg[int(dst_index_id)][1]]
        # sentences.append(sentence)
        add_node_properties(nodes, src_index_id, properties)
        add_node_properties(nodes, dst_index_id, properties)

def create_node_list(cur):
    nodeid2msg = {}
    
    # netflow
    sql = """
        select * from netflow_node_table;
        """
    cur.execute(sql)
    records = cur.fetchall()
    for i in records:
        src_port = str(i[3]) if i[3] else "-1"
        dst_port = str(i[5]) if i[5] else "-1"
        remote_ip = str(i[2]) + ":" + str(src_port) + "->" + str(i[4]) + ":" + str(dst_port)
        # remote_ip = i[2] + ":" + str(src_port) + "->" + i[4] + ":" + str(i[5])
        nodeid2msg[i[-1]] = ("netflow", remote_ip)

    # subject
    sql = """
    select * from subject_node_table;
    """
    cur.execute(sql)
    records = cur.fetchall()
    if "theia" in dbname or "optc" in dbname:
        for i in records:
            path = str(i[2])
            cmd = str(i[3])
            nodeid2msg[i[-1]] = ('subject', path + ' ' +cmd, i[0])
    else:
        for i in records:
            path = str(i[2])
            cmd = str(i[3])
            nodeid2msg[i[-1]] = ('subject', cmd, i[0])

    # file
    sql = """
    select * from file_node_table;
    """
    cur.execute(sql)
    records = cur.fetchall()
    for i in records:
        path = str(i[2])
        nodeid2msg[i[-1]] = ('file', path)

    return nodeid2msg #{hash_id:index_id}

if __name__ == "__main__":
    # connect to the database
    conn = psycopg2.connect(host=HOST, port=PORT, user=user, password=password, dbname=dbname)
    cur = conn.cursor()
    dataset_config = config.DATASET_DEFAULT_CONFIG[cli_args.dataset]
    days = dataset_config['train_days'] + dataset_config['test_days'] + dataset_config['val_days']
    # days = [3,4,5,6,7,8,9,10,11,12,13]
    nodeid2msg = create_node_list(cur)
    nodes = {}
    for day in days:
        get_phrases(cur, day, nodeid2msg, nodes)
        phrases = []
        for _, props in nodes.items():
            phrases.append(props)
    print(f"Total sentences collected: {len(phrases)}")
    # train Word2Vec model
    model = Word2Vec(
        sentences=phrases,
        vector_size=32,
        window=5,
        min_count=1,
        workers=128,
        epochs=200,
        compute_loss=True,
        sg = 1,
        callbacks=[EpochSaver()]
    )
    # model.save(f'./result/{model_name}')
    model.save(config.get_w2v_model_path(cli_args))
    cur.close()
    conn.close()