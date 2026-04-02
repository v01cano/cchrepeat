"""View IOCs data in database"""
from util import get_postgres_connection
import sys

try:
    conn = get_postgres_connection()
    if not conn:
        print("Cannot connect to PostgreSQL")
        sys.exit(1)

    cur = conn.cursor()

    # Get row count
    cur.execute('SELECT COUNT(*) FROM "IOCs"')
    count = cur.fetchone()[0]
    print(f"Total IOCs in database: {count}\n")

    if count > 0:
        # Get all IOCs
        cur.execute('SELECT * FROM "IOCs"')
        rows = cur.fetchall()
        
        print("=" * 120)
        for idx, row in enumerate(rows, 1):
            graph_name, node_uuid, node_type, label, similar_uuid, similar_label, reason = row
            print(f"\n[IOC #{idx}]")
            print(f"  Graph Name:         {graph_name}")
            print(f"  Node UUID:          {node_uuid}")
            print(f"  Node Type:          {node_type}")
            print(f"  Label:              {label}")
            print(f"  Similar Node UUID:  {similar_uuid}")
            print(f"  Similar Node Label: {similar_label}")
            if reason:
                print(f"  Reason:             {reason[:200] if len(reason) > 200 else reason}{'...' if len(reason) > 200 else ''}")
            else:
                print(f"  Reason:             None")
            print("-" * 120)
    else:
        print("No IOCs found in database")

    conn.close()
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
