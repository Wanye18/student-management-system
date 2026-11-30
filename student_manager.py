
""" Lab 1 .

This is command-line app that keeps a record of each student: their course,
their status, and their marks.

New this lab:
    - the data model: each student is a dictionary, and a list holds them all
    - two pre-built packages: datetime for dates, statistics for averages
    - docstrings and comments that explain the code

Run:
    python student_manager.py
"""

import json
from datetime import date
from pathlib import Path
from statistics import mean

DATA_FILE = Path(__file__).resolve().parent / "data" / "students.json"
def average(marks: dict[str, int]) -> float | None:
    """Return the average mark, or None if there are no marks yet."""
    if not marks:
        return None
    return round(mean(marks.values()), 1)

def load_students(path: Path) -> list[dict]:
    """Return the students saved in the JSON file, or an empty list."""
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_students(path: Path, students: list[dict]) -> None:
    """Save every student to the JSON file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=2)

students =[

        ]


def next_id(students: list[dict]) -> int:
    """Return an ID one higher than the highest in use, so IDs never repeat."""
    return max((student["id"] for student in students), default=0) + 1

def grade_band(mark: float | None) -> str:
    """Return the grade band for an average mark."""
    if mark is None:
        return "No marks"
    if mark >= 70:
        return "Distinction"
    if mark >= 60:
        return "Merit"
    if mark >= 50:
        return "Pass"
    return "Fail"

def describe_start(start_date: str, today: date) -> str:
    """Return how long ago the course started, or how soon it starts."""
    days = (date.fromisoformat(start_date) - today).days
    # A positive number of days means the start date is still in the future.
    if days > 0:
        return f"starts in {days} days"
    return f"{-days / 365.25:.1f} years"


def show_students(students: list[dict], today: date) -> None:
    """Print the students as a table, or a message if there are none."""
    if not students:
        print("No students to show.")
        return
    print(
        f"{'ID':<4}{'Name':<20}{'Course':<22}{'Status':<10}"
        f"{'Average':<9}{'Grade':<13}{'Studying for'}"
    )
    for student in students:
        mark = average(student["marks"])
        shown = "-" if mark is None else mark
        print(
            f"{student['id']:<4}{student['name']:<20}"
            f"{student['course']:<22}{student['status']:<10}"
            f"{shown:<9}{grade_band(mark):<13}"
            f"{describe_start(student['start_date'], today)}"
        )


def create_student(students: list[dict]) -> dict:
            """Ask for a new student's details and return them as a dictionary."""
            return {
                "id": next_id(students),
                "name": input("Name: "),
                "email": input("Email: "),
                "course": input("Course: "),
                "start_date": input("Start date (YYYY-MM-DD): "),
                "status": "Applied",
                "marks": {},
            }


def main() -> None:
    """Show the saved students, offer to add one, then save."""
    today = date.today()
    students = load_students(DATA_FILE)
    show_students(students, today)
    answer = input("\nAdd a student? (yes/no): ")
    if answer.strip().lower() == "yes":
        student = create_student(students)
        students.append(student)
        save_students(DATA_FILE, students)
        print(f"Added {student['name']} with ID {student['id']}.\n")
        show_students(students, today)






if __name__ == "__main__":
    main()

ye