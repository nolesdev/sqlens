import mysql.connector

class MySQLConnector:
    def __init__(self, conn_str):
        # basic parse mysql://user:pass@host/db
        parts = conn_str.replace('mysql://', '').split('@')
        user_pass = parts[0].split(':')
        host_db = parts[1].split('/')
        
        self.config = {
            'user': user_pass[0],
            'password': user_pass[1] if len(user_pass) > 1 else '',
            'host': host_db[0],
            'database': host_db[1]
        }

    def explain(self, query):
        conn = mysql.connector.connect(**self.config)
        cur = conn.cursor(dictionary=True)
        cur.execute(f"EXPLAIN FORMAT=JSON {query}")
        results = cur.fetchall()
        conn.close()
        return [str(r) for r in results]
