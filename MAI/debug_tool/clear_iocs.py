"""Clear IOCs table"""
from util import get_postgres_connection

conn = get_postgres_connection()
if not conn:
    print("Cannot connect to PostgreSQL")
    exit(1)

cur = conn.cursor()
cur.execute('TRUNCATE TABLE "IOCs"')
conn.commit()

cur.execute('SELECT COUNT(*) FROM "IOCs"')
count = cur.fetchone()[0]
print(f"IOCs table cleared. Current row count: {count}")

conn.close()
