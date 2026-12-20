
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
    conn.execute(
        "CREATE TABLE IF NOT EXISTS updates ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "member TEXT NOT NULL, "
        "message TEXT NOT NULL)"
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

def add_update(member, message):
    member = member.strip()
    message = message.strip()
    if not member or not message:
        raise ValueError("Member and message required")
    with closing(connect()) as conn, conn:
        cur = conn.execute(
            "INSERT INTO updates (member, message) VALUES (?, ?)",
            (member, message),
        )
    return {"id": cur.lastrowid, "member": member, "message": message}


def load_updates():
    with closing(connect()) as conn:
        rows = conn.execute("SELECT id, member, message FROM updates").fetchall()
    return [{"id": i, "member": m, "message": msg} for i, m, msg in rows]

def delete_task(task_id):
    with closing(connect()) as conn, conn:
        cur = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    return cur.rowcount > 0