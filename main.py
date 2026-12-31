"""Menu-driven entry point."""
from pathlib import Path

from analyzer import analytics
from analyzer.exceptions import (DuplicateStudentError, StorageError,
                                 StudentNotFoundError, ValidationError)
from analyzer.manager import StudentManager
from analyzer.models import SUBJECTS
from analyzer.storage import JsonStorage

BASE = Path(__file__).parent

MENU = """
1. Add student
2. Search student
3. Update marks
4. Delete student
5. Performance report
6. Export report to CSV
0. Exit"""


def read_marks():
    return {subject: input(f"{subject} marks: ") for subject in SUBJECTS}


def handle(choice, manager):
    if choice == "1":
        roll_no = input("Roll number: ")
        name = input("Name: ")
        print("Added:", manager.add(roll_no, name, read_marks()))
    elif choice == "2":
        print(manager.find(input("Roll number: ")))
    elif choice == "3":
        student = manager.find(input("Roll number: "))
        print("Updated:", manager.update_marks(student.roll_no, read_marks()))
    elif choice == "4":
        print("Deleted:", manager.delete(input("Roll number: ")))
    elif choice in ("5", "6"):
        report = analytics.build_report(manager.students)
        if report.empty:
            print("No students yet.")
        elif choice == "5":
            print(report.to_string(index=False))
            print("\nSubject statistics:")
            print(analytics.subject_stats(report).to_string())
        else:
            path = analytics.export_csv(report, BASE / "data" / "report.csv")
            print("Saved to", path)
    else:
        print("Invalid choice.")


def main():
    try:
        manager = StudentManager(JsonStorage(BASE / "data" / "students.json"))
    except StorageError as error:
        print(error)
        return

    while True:
        print(MENU)
        try:
            choice = input("Choose: ").strip()
            if choice == "0":
                break
            handle(choice, manager)
        except (ValidationError, DuplicateStudentError,
                StudentNotFoundError, StorageError, OSError) as error:
            print("Error:", error)
        except (KeyboardInterrupt, EOFError):
            break
    print("Bye!")


if __name__ == "__main__":
    main()
