import json
import sqlite3
from datetime import datetime

class Question:
    def __init__(self, prompt: str, options: list, answer: str):
        self.prompt = prompt
        self.options = options
        self.answer = answer

    def ask(self):
        print(self.prompt)
        for idx, opt in enumerate(self.options, start=1):
            print(f"{idx}. {opt}")
        choice = input("Your answer (number): ")
        try:
            return self.options[int(choice)-1] == self.answer
        except (ValueError, IndexError):
            print("Invalid choice.")
            return False

class Quiz:
    def __init__(self, db_path="quiz_results.db"):
        self.db_path = db_path
        self.questions = []
        self._setup_db()

    def _setup_db(self):
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        cur.execute('''
            CREATE TABLE IF NOT EXISTS results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                score INTEGER
            )
        ''')
        conn.commit()
        conn.close()

    def load_questions(self, filepath="data/questions.json"):
        with open(filepath, 'r') as f:
            data = json.load(f)
        for item in data.get("questions", []):
            q = Question(item["prompt"], item["options"], item["answer"])
            self.questions.append(q)

    def run(self):
        print("=== Quiz Time ===")
        score = 0
        for q in self.questions:
            if q.ask():
                print("Correct!")
                score += 1
            else:
                print(f"Wrong! Correct answer: {q.answer}")
        print(f"Your score: {score}/{len(self.questions)}")
        self._save_result(score)

    def _save_result(self, score):
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        cur.execute("INSERT INTO results (timestamp, score) VALUES (?, ?)",
                    (datetime.now().isoformat(), score))
        conn.commit()
        conn.close()

    def show_history(self):
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        cur.execute("SELECT timestamp, score FROM results ORDER BY id DESC LIMIT 10")
        rows = cur.fetchall()
        print("=== Quiz History ===")
        for row in rows:
            print(f"{row[0]} → {row[1]}")
        conn.close()
