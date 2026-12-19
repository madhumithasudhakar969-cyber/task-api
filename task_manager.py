
import sqlite3
from contextlib import closing

DB = "tasks.db"


def connect():
    conn = sqlite3.connect(DB)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS tasks ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "title TEXT NOT NULL, "
        "done INTEGER NOT NULL DEFAULT 0)"
    )
    return conn


def load_tasks():
    with closing(connect()) as conn:
        rows = conn.execute("SELECT id, title, done FROM tasks").fetchall()
    return [{"id": i, "title": t, "done": bool(d)} for i, t, d in rows]


def add_task(title):
    title = title.strip()
    if not title:
        raise ValueError("Title empty-ah irukka koodadhu")
    with closing(connect()) as conn, conn:
        cur = conn.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
    return {"id": cur.lastrowid, "title": title, "done": False}


def complete_task(task_id):
    with closing(connect()) as conn, conn:
        cur = conn.execute("UPDATE tasks SET done = 1 WHERE id = ?", (task_id,))
    return cur.rowcount > 0
