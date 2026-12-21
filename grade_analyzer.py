"""Student Grade Analyzer: enter marks, calculate results, print reports."""

import math
import re

# ---------- Settings (change these if your task gives other rules) ----------
MAX_MARK = 100
PASS_MARK = 40  # minimum needed in EVERY subject
MAX_STUDENTS = 100
SUBJECTS = ["Maths", "Science", "English", "Computer", "Social"]
GRADE_TABLE = [(90, "A+"), (80, "A"), (70, "B"), (60, "C"), (50, "D"), (40, "E")]
LINE = "+" + "-" * 46 + "+"


# ---------- Calculations (no input or print here, so they are testable) ----------
def is_valid_mark(mark):
    """True if mark is between 0 and MAX_MARK (also rejects nan and inf)."""
    return 0 <= mark <= MAX_MARK


def check_marks(marks):
    """Stop with a clear error instead of giving a wrong answer."""
    if not marks:
        raise ValueError("No subject marks available.")
    for subject, mark in marks.items():
        if not isinstance(mark, (int, float)) or not is_valid_mark(mark):
            raise ValueError(f"Invalid mark for {subject}: {mark!r}")


def calculate_total(marks):
    """marks is a dictionary: {subject: mark}."""
    check_marks(marks)
    return round(sum(marks.values()), 6)


def calculate_average(marks):
    return round(calculate_total(marks) / len(marks), 6)


def calculate_percentage(marks):
    return round(calculate_total(marks) * 100 / (len(marks) * MAX_MARK), 6)


def show(value):
    """Cut (do not round up) to 2 decimals, so 89.998 never prints as 90.00."""
    return f"{math.floor(round(value * 100, 4)) / 100:.2f}"


def failed_subjects(marks):
    return [subject for subject, mark in marks.items() if mark < PASS_MARK]


def get_status(marks):
    check_marks(marks)
    if failed_subjects(marks):
        return "FAIL"
    return "PASS"


def get_grade(marks):
    """A student who fails any subject gets F, whatever the percentage."""
    if get_status(marks) == "FAIL":
        return "F"
    percentage = calculate_percentage(marks)
    for minimum, grade in GRADE_TABLE:
        if percentage >= minimum:
            return grade
    return "F"


def analyze_student(roll_no, name, marks):
    """Build one result record (a dictionary)."""
    return {
        "roll_no": roll_no,
        "name": name,
        "marks": marks,
        "total": calculate_total(marks),
        "average": calculate_average(marks),
        "percentage": calculate_percentage(marks),
        "grade": get_grade(marks),
        "status": get_status(marks),
        "failed": failed_subjects(marks),
    }


def class_summary(students):
    """students is a list of result records. Returns None if it is empty."""
    if not students:
        return None
    passed = sum(1 for s in students if s["status"] == "PASS")
    highest = max(s["percentage"] for s in students)
    lowest = min(s["percentage"] for s in students)
    return {
        "count": len(students),
        "passed": passed,
        "failed": len(students) - passed,
        "pass_rate": round(passed * 100 / len(students), 2),
        "class_average": round(sum(s["percentage"] for s in students) / len(students), 6),
        "highest": highest,
        "toppers": [s["name"] for s in students if s["percentage"] == highest],
        "lowest": lowest,
    }


# ---------- Input ----------
def read_text(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("  This cannot be empty.")


def parse_mark(text):
    """Return the mark as a number, or None if the text is not acceptable."""
    text = text.strip()
    if not re.fullmatch(r"[0-9]+(\.[0-9]{1,2})?", text):
        return None
    mark = float(text)
    return mark if is_valid_mark(mark) else None


def parse_count(text, limit):
    """Return a whole number from 1 to limit, or None."""
    text = text.strip()
    if not re.fullmatch(r"[0-9]+", text):
        return None
    count = int(text)
    return count if 1 <= count <= limit else None


def read_mark(subject):
    while True:
        mark = parse_mark(input(f"  {subject} (0-{MAX_MARK}): "))
        if mark is not None:
            return mark
        print(f"  Enter a number from 0 to {MAX_MARK}, at most 2 decimal places.")


def read_count(limit):
    while True:
        count = parse_count(input(f"How many students? (1-{limit}): "), limit)
        if count is not None:
            return count
        print(f"  Enter a whole number from 1 to {limit}.")


def find_student(students, roll_no):
    for student in students:
        if student["roll_no"].lower() == roll_no.lower():
            return student
    return None


def add_student(students):
    while True:
        roll_no = read_text("Roll number: ")
        if not find_student(students, roll_no):
            break
        print("  That roll number already exists. Enter a different one.")
    name = read_text("Student name: ")
    marks = {subject: read_mark(subject) for subject in SUBJECTS}
    students.append(analyze_student(roll_no, name, marks))
    print("Student added.")


def add_students(students):
    space = MAX_STUDENTS - len(students)
    if space <= 0:
        print(f"Limit of {MAX_STUDENTS} students reached.")
        return
    count = read_count(space)
    for number in range(1, count + 1):
        print(f"\n--- Student {number} of {count} ---")
        add_student(students)


# ---------- Reports ----------
def print_report(student):
    print(LINE)
    print(f" REPORT CARD : {student['name']} (Roll {student['roll_no']})")
    print(LINE)
    for subject, mark in student["marks"].items():
        note = "" if mark >= PASS_MARK else "<- below pass mark"
        print(f" {subject:<12}{show(mark):>8}  {note}")
    print(LINE)
    print(f" Total      : {show(student['total'])} / {len(student['marks']) * MAX_MARK}")
    print(f" Average    : {show(student['average'])}")
    print(f" Percentage : {show(student['percentage'])}%")
    print(f" Grade      : {student['grade']}")
    print(f" Result     : {student['status']}")
    print(LINE)


def print_all(students):
    if not students:
        print("No students yet.")
        return
    print(f"{'Roll':<12}{'Name':<16}{'Total':>8}{'Percent':>9}{'Grade':>7}{'Result':>8}")
    print("-" * 60)
    for s in students:
        print(f"{s['roll_no']:<11} {s['name'][:15]:<16}{show(s['total']):>8}"
              f"{show(s['percentage']):>9}{s['grade']:>7}{s['status']:>8}")


def print_summary(students):
    summary = class_summary(students)
    if summary is None:
        print("No students yet.")
        return
    print(LINE)
    print(" CLASS SUMMARY")
    print(LINE)
    print(f" Students      : {summary['count']}")
    print(f" Passed/Failed : {summary['passed']} / {summary['failed']}")
    print(f" Pass rate     : {summary['pass_rate']:.2f}%")
    print(f" Class average : {show(summary['class_average'])}%")
    print(f" Highest       : {show(summary['highest'])}% ({', '.join(summary['toppers'])})")
    print(f" Lowest        : {show(summary['lowest'])}%")
    print(LINE)


# ---------- Menu ----------
def main():
    students = []
    while True:
        print("\n===== STUDENT GRADE ANALYZER =====")
        print("1. Add students")
        print("2. View one report card")
        print("3. View all students")
        print("4. Class summary")
        print("5. Exit")
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            add_students(students)
        elif choice == "2":
            student = find_student(students, read_text("Roll number: "))
            if student:
                print_report(student)
            else:
                print("Student not found.")
        elif choice == "3":
            print_all(students)
        elif choice == "4":
            print_summary(students)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
