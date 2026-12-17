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
STATUSES = ["Applied", "Enrolled", "Graduated"]
COURSES = ["Software Development", "Data Science", "Cyber Security"]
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
    except json.JSONDecodeError:
        print(f"Warning: {path.name} is damaged, so the list starts empty.")
        return []

def next_id(students: list[dict]) -> int:
    """Return an ID one higher than the highest in use, so IDs never repeat."""
    return max((student["id"] for student in students), default=0) + 1

def parse_text(text: str) -> str:
    """Return the text without extra spaces; raise ValueError if empty."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("This cannot be empty.")
    return cleaned


def parse_email(text: str) -> str:
    """Return a lower-case email address, or raise ValueError."""
    email = text.strip().lower()
    name, _, domain = email.partition("@")
    # Needs text before the @, exactly one @, and a dot in the part after it.
    if not name or "@" in domain or "." not in domain:
        raise ValueError("Enter an email such as ada@uni.ac.uk.")
    return email


def parse_choice(text: str, options: list[str]) -> str:
    """Return the option matching text, any capitals, or raise ValueError."""
    for option in options:
        if text.strip().lower() == option.lower():
            return option
    raise ValueError(f"Choose one of: {', '.join(options)}.")


def parse_date(text: str) -> str:
    """Return a date written as YYYY-MM-DD, or raise ValueError."""
    try:
        datetime.strptime(text.strip(), "%Y-%m-%d")
    except ValueError:
        raise ValueError(
            "Write the date as YYYY-MM-DD, for example 2025-09-22."
        ) from None
    return text.strip()


def parse_mark(text: str) -> int:
    """Return a whole-number mark from 0 to 100, or raise ValueError."""
    try:
        mark = int(text)
    except ValueError:
        raise ValueError("The mark must be a whole number.") from None
    if not 0 <= mark <= 100:
        raise ValueError("The mark must be from 0 to 100.")
    return mark
def ask(prompt: str, parse, *args):
    """Keep asking until parse accepts the answer, then return it."""
    while True:
        try:
            return parse(input(prompt), *args)
        except ValueError as error:
            print(f"  {error} Please try again.")

def find_student(students: list[dict], student_id: int) -> dict | None:
    """Return the student with this ID, or None if there is no such student."""
    for student in students:
        if student["id"] == student_id:
            return student
    return None

def add_student(students: list[dict]) -> None:
    """Ask for a new student's details, add them and save."""
    student = {
        "id": next_id(students),
        "name": ask("Name: ", parse_text),
        "email": ask("Email: ", parse_email),
        "course": ask("Course: ", parse_choice, COURSES),
        "start_date": ask("Start date (YYYY-MM-DD): ", parse_date),
        "status": STATUSES[0],
        "marks": {},
    }
    students.append(student)
    save_students(DATA_FILE, students)
    print(f"Added {student['name']} with ID {student['id']}.")


def view_students(students: list[dict]) -> None:
    """Show the class list with today's date."""
    show_students(students, date.today())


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

def parse_date(text: str) -> str:
    """Return a date written as YYYY-MM-DD, or raise ValueError."""
    try:
        date.fromisoformat(text.strip())
    except ValueError:
        raise ValueError(
            "Write the date as YYYY-MM-DD, for example 2025-09-22."
        ) from None
    return text.strip()

def ask_for_student(students: list[dict]) -> dict | None:
    """Ask for a student ID and return that student, or None."""
    if not students:
        print("No students yet.")
        return None
    try:
        student_id = int(input("Student ID: ").strip())
    except ValueError:
        print("  The ID must be a whole number.")
        return None
    student = find_student(students, student_id)
    if student is None:
        print(f"  No student has ID {student_id}.")
    return student




def record_mark(students: list[dict]) -> None:
    """Record a module mark for a student, replacing any earlier mark."""
    student = ask_for_student(students)
    if student is None:
        return
    module = ask("Module: ", parse_text)
    student["marks"][module] = ask("Mark (0-100): ", parse_mark)
    save_students(DATA_FILE, students)
    print(f"Recorded {module} for {student['name']}.")
    for name, mark in student["marks"].items():
        print(f"  {name}: {mark}")





def advance_status(students: list[dict]) -> None:
    """Move a student on: Applied, then Enrolled, then Graduated."""
    student = ask_for_student(students)
    if student is None:
        return
    position = STATUSES.index(student["status"])
    # The last status has nowhere to go, so stop instead of wrapping round.
    if position == len(STATUSES) - 1:
        print(f"{student['name']} is already {student['status']}.")
        return
    student["status"] = STATUSES[position + 1]
    save_students(DATA_FILE, students)
    print(f"{student['name']} is now {student['status']}.")



def delete_student(students: list[dict]) -> None:
    """Delete a student after the user confirms."""
    student = ask_for_student(students)
    if student is None:
        return
    answer = input(f"Delete {student['name']}? Type yes to confirm: ")
    if answer.strip().lower() != "yes":
        print("Nothing was deleted.")
        return
    students.remove(student)
    save_students(DATA_FILE, students)
    print(f"Deleted {student['name']}.")

def update_student(students: list[dict]) -> None:
        """Change a student's details. Pressing Enter keeps the current value."""
        student = ask_for_student(students)
        if student is None:
            return
        print("Press Enter to keep the current value.")
        fields = [
            ("name", parse_text, []),
            ("email", parse_email, []),
            ("course", parse_choice, [COURSES]),
            ("start_date", parse_date, []),
        ]
        for field, parse, extra in fields:
            while True:
                text = input(f"{field} [{student[field]}]: ")
                if text == "":
                    break
                try:
                    student[field] = parse(text, *extra)
                    break
                except ValueError as error:
                    print(f"  {error} Please try again.")
        save_students(DATA_FILE, students)
        print(f"Updated student {student['id']}.")


def main() -> None:
    """Show the menu until the user chooses to quit."""
    students = load_students(DATA_FILE)
    while True:
        print("\n=== Student Management System ===")
        print("1. Add a student     2. View students   3. Record a mark")
        print("4. Update details    5. Next status     6. Delete a student")
        print("7. Quit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            record_mark(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            advance_status(students)
        elif choice == "6":
            delete_student(students)
        elif choice == "7":
            print("Goodbye.")
            break
        else:
            print("  Please choose a number from 1 to 7.")

if __name__=="__main__":
 main()

def search_students(students: list[dict], keyword: str) -> list[dict]:
    """Return the students whose name contains the keyword, any capitals."""
    keyword = keyword.lower()
    return [s for s in students if keyword in s["name"].lower()]


def filter_by(students: list[dict], field: str, value: str) -> list[dict]:
    """Return only the students whose field has this value."""
    return [student for student in students if student[field] == value]

def merge_sort(students: list[dict], key) -> list[dict]:
    """Return a new list of the students in order of key, using merge sort."""
    # Base case: a list of 0 or 1 students is already in order.
    if len(students) <= 1:
        return list(students)
    # Recursive case: sort each half, then merge the two sorted halves.
    middle = len(students) // 2
    left = merge_sort(students[:middle], key)
    right = merge_sort(students[middle:], key)
    return merge(left, right, key)


def merge(left: list[dict], right: list[dict], key) -> list[dict]:
    """Combine two sorted lists into one sorted list."""
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    # One list has run out; the rest of the other is already in order.
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

def ranking_key(student: dict) -> float:
    """Return a sort key that puts the highest average first."""
    mark = average(student["marks"])
    # Students with no marks go last, below anyone who has a mark.
    return 1 if mark is None else -mark


SORT_KEYS = {
    "1": ranking_key,
    "2": lambda student: student["name"].lower(),
    "3": lambda student: student["start_date"],
}

def top_students(students: list[dict], how_many: int) -> list[dict]:
    """Return the students with the highest averages, best first."""
    with_marks = [s for s in students if s["marks"]]
    return merge_sort(with_marks, ranking_key)[:how_many]

### Reports code below

def reports(students: list[dict]) -> None:
    """Search, filter, sort, or show the top three students."""
    today = date.today()
    print("1. Search by name  2. Filter by course  3. Filter by status")
    print("4. Sort            5. Top three students")
    choice = input("Choose: ").strip()
    if choice == "1":
        found = search_students(students, input("Name contains: "))
        show_students(found, today)
    elif choice == "2":
        course = ask("Course: ", parse_choice, COURSES)
        show_students(filter_by(students, "course", course), today)
    elif choice == "3":
        status = ask("Status: ", parse_choice, STATUSES)
        show_students(filter_by(students, "status", status), today)
    elif choice == "4":
        print("Sort by: 1. Average, highest first  2. Name  3. Start date")
        key = SORT_KEYS.get(input("Choose: ").strip())
        if key is None:
            print("  Please choose 1, 2 or 3.")
            return
        show_students(merge_sort(students, key), today)
    elif choice == "5":
        show_students(top_students(students, 3), today)
    else:
        print("  Please choose a number from 1 to 5.")

