import re

def get_connector(conn_str):
    if conn_str.startswith('postgres://') or conn_str.startswith('postgresql://'):
        from .postgres import PostgresConnector
        return PostgresConnector(conn_str)
    elif conn_str.startswith('mysql://'):
        from .mysql import MySQLConnector
        return MySQLConnector(conn_str)
    elif conn_str.startswith('sqlite://'):
        from .sqlite import SQLiteConnector
        return SQLiteConnector(conn_str)
    else:
        raise ValueError("Unsupported connection string")
