import psycopg2
from psycopg2.extras import RealDictCursor

class PostgresConnector:
    def __init__(self, conn_str):
        self.conn_str = conn_str

    def explain(self, query):
        conn = psycopg2.connect(self.conn_str)
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute(f"EXPLAIN ANALYZE {query}")
        results = cur.fetchall()
        conn.close()
        return [list(r.values())[0] for r in results]
