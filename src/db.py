import sqlite3
from pathlib import Path

DB_PATH = Path("data") / "serp.db"

def get_conn():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)

def init_db():
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("""
        CREATE TABLE IF NOT EXISTS runs (
            run_id TEXT PRIMARY KEY,
            created_at TEXT,
            gl TEXT,
            hl TEXT,
            keyword_count INTEGER
        )
        """)
        cur.execute("""
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            run_id TEXT,
            keyword TEXT,
            position INTEGER,
            title TEXT,
            url TEXT,
            domain TEXT,
            snippet TEXT,
            error TEXT
        )
        """)
        conn.commit()

def insert_run(run_id, created_at, gl, hl, keyword_count):
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO runs(run_id, created_at, gl, hl, keyword_count) VALUES (?, ?, ?, ?, ?)",
            (run_id, created_at, gl, hl, keyword_count)
        )
        conn.commit()

def insert_result(run_id, keyword, position, title, url, domain, snippet, error=None):
    with get_conn() as conn:
        conn.execute(
            """INSERT INTO results(run_id, keyword, position, title, url, domain, snippet, error)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (run_id, keyword, position, title, url, domain, snippet, error)
        )
        conn.commit()

def list_runs():
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("SELECT run_id, created_at, gl, hl, keyword_count FROM runs ORDER BY created_at DESC")
        return cur.fetchall()

def get_results(run_id):
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("""SELECT keyword, position, title, url, domain, snippet, error
                       FROM results WHERE run_id=? ORDER BY keyword, position""", (run_id,))
        return cur.fetchall()
