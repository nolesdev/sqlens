import sqlite3

class SQLiteConnector:
    def __init__(self, conn_str):
        self.db_path = conn_str.replace('sqlite://', '').replace('/', '')

    def explain(self, query):
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        cur.execute(f"EXPLAIN QUERY PLAN {query}")
        results = cur.fetchall()
        conn.close()
        return [str(r) for r in results]
