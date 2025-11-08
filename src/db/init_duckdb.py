# src/db/init_duckdb.py
import os
import duckdb
from dotenv import load_dotenv

def get_con(db_path: str) -> duckdb.DuckDBPyConnection:
    return duckdb.connect(db_path)

def init_db(db_path: str):
    con = get_con(db_path)
    con.execute("SELECT 1")  # simple sanity query
    print(f"DB ready: {db_path}")

if __name__ == "__main__":
    load_dotenv()  # reads .env if present
    db_path = os.getenv("DB_PATH", "./local.duckdb")
    init_db(db_path)
