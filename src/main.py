from quiz import Quiz
from tasks import TaskLogger, Task

def main_menu():
    print("\n=== Workshop Quiz & Task Tracker ===")
    print("1. Take Quiz")
    print("2. View Quiz History")
    print("3. Log Maintenance Task")
    print("4. View Recent Tasks")
    print("5. View Top Quiz Scores")   # new option
    print("6. Exit")

    choice = input("Your choice: ")
    return choice

def main():
    quiz = Quiz()
    quiz.load_questions("data/questions.json")

    task_logger = TaskLogger()

    while True:
        choice = main_menu()
        if choice == "1":
            quiz.run()
        elif choice == "2":
            quiz.show_history()
        elif choice == "3":
            machine = input("Machine Name: ")
            desc = input("Task Description: ")
            task = Task(machine, desc)
            task_logger.add_task(task)
        elif choice == "4":
            task_logger.view_tasks()
        elif choice == "5":
            quiz.show_top_scores()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
    