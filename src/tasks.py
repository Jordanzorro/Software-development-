import sqlite3
from datetime import datetime

class Task:
    def __init__(self, machine: str, description: str, date: str = None):
        self.machine = machine
        self.description = description
        self.date = date or datetime.now().date().isoformat()

class TaskLogger:
    def __init__(self, db_path="tasks.db"):
        self.db_path = db_path
        self._setup_db()

    def _setup_db(self):
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        cur.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                machine TEXT,
                description TEXT,
                date TEXT
            )
        ''')
        conn.commit()
        conn.close()

    def add_task(self, task: Task):
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        cur.execute("INSERT INTO tasks (machine, description, date) VALUES (?, ?, ?)",
                    (task.machine, task.description, task.date))
        conn.commit()
        conn.close()
        print("Task logged.")

    def view_tasks(self, limit=10):
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        cur.execute("SELECT date, machine, description FROM tasks ORDER BY id DESC LIMIT ?", (limit,))
        rows = cur.fetchall()
        print("=== Recent Tasks ===")
        for row in rows:
            print(f"{row[0]} | Machine: {row[1]} | Description: {row[2]}")
        conn.close()