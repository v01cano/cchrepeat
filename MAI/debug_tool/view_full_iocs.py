"""View full IOC details"""
from util import get_postgres_connection
import sys

try:
    conn = get_postgres_connection()
    if not conn:
        print("Cannot connect to PostgreSQL")
        sys.exit(1)

    cur = conn.cursor()
    cur.execute('SELECT * FROM "IOCs"')
    rows = cur.fetchall()
    
    print(f"Total IOCs: {len(rows)}\n")
    
    for idx, row in enumerate(rows, 1):
        graph_name, node_uuid, node_type, label, similar_uuid, similar_label, reason = row
        print("=" * 120)
        print(f"[IOC #{idx}]")
        print(f"Graph Name:         {graph_name}")
        print(f"Node UUID:          {node_uuid}")
        print(f"Node Type:          {node_type}")
        print(f"Label:              {label}")
        print(f"Similar Node UUID:  {similar_uuid or 'N/A'}")
        print(f"Similar Node Label: {similar_label or 'N/A'}")
        print(f"\nReason (full text):")
        print(reason or 'N/A')
        print()

    conn.close()
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
