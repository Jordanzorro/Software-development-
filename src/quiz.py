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
            if self.options[int(choice)-1] == self.answer:
                return True
            else:
                return False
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
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        for item in data.get("questions", []):
            q = Question(item["prompt"], item["options"], item["answer"])
            self.questions.append(q)

    def run(self):
        print("\n=== Quiz Time ===")
        print("Type 'q' anytime to quit the quiz and return to the main menu.")
        score = 0
        total = len(self.questions)

        for q in self.questions:
            print()  # blank line for readability
            print(q.prompt)
            for idx, opt in enumerate(q.options, start=1):
                print(f"{idx}. {opt}")
            choice = input("Your answer (number) or 'q' to quit: ")

            if choice.lower() == 'q':
                print("Exiting quiz early. Current score will be saved.")
                break

            try:
                num = int(choice)
                if num < 1 or num > len(q.options):
                    print("Invalid option number. Moving to next question.")
                elif q.options[num-1] == q.answer:
                    print("Correct!")
                    score += 1
                else:
                    print(f"Wrong! Correct answer: {q.answer}")
            except ValueError:
                print("Invalid input (not a number). Moving to next question.")

        print(f"\nYour score: {score}/{total}")
        self._save_result(score)
        input("\nPress Enter to return to main menu…")

    def _save_result(self, score):
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO results (timestamp, score) VALUES (?, ?)",
            (datetime.now().isoformat(), score)
        )
        conn.commit()
        conn.close()

    def show_history(self, limit=10):
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        cur.execute("SELECT timestamp, score FROM results ORDER BY id DESC LIMIT ?", (limit,))
        rows = cur.fetchall()
        print("=== Quiz History ===")
        if not rows:
            print("No quiz results available yet.")
        else:
            for row in rows:
                print(f"{row[0]} → Score: {row[1]}")
        conn.close()

    def show_top_scores(self, limit=5):
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        cur.execute(
            "SELECT timestamp, score FROM results ORDER BY score DESC, timestamp ASC LIMIT ?",
            (limit,)
        )
        rows = cur.fetchall()
        print("=== Top Quiz Scores ===")
        if not rows:
            print("No quiz results available yet.")
        else:
            for idx, row in enumerate(rows, start=1):
                print(f"{idx}. {row[0]} → Score: {row[1]}")
        conn.close()
