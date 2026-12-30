"""
Student Marks Manager (final)
Add students with marks in 3 subjects, view the table, find the topper,
and save/load everything from students.csv.
"""
import csv

FILE_NAME = "students.csv"
SUBJECTS = ["Maths", "Physics", "Programming"]
students = []  # each student is a dict: {"name": str, "roll": str, "marks": [int, int, int]}


def read_marks(subject):
    """Keep asking until the user types a whole number from 0 to 100."""
    while True:
        text = input(f"  {subject} marks (0-100): ")
        try:
            marks = int(text)
        except ValueError:
            print("  Please type a whole number.")
            continue
        if 0 <= marks <= 100:
            return marks
        print("  Marks must be between 0 and 100.")


def get_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    return "F"


def add_student():
    name = input("Student name: ").strip()
    roll = input("Roll number: ").strip()
    if not name or not roll:
        print("Name and roll number can't be empty.")
        return
    if any(s["roll"] == roll for s in students):
        print("A student with that roll number already exists.")
        return
    marks = [read_marks(subject) for subject in SUBJECTS]
    students.append({"name": name, "roll": roll, "marks": marks})
    print(f"Added {name}.")


def view_students():
    if not students:
        print("No students yet.")
        return

    short = [s[:4] for s in SUBJECTS]  # Math, Phys, Prog
    print(f"\n{'Roll':<10}{'Name':<16}" + "".join(f"{s:>6}" for s in short)
          + f"{'Total':>7}{'%':>8}{'Grade':>7}")
    for s in students:
        total = sum(s["marks"])
        percentage = total / len(SUBJECTS)  # each subject is out of 100
        row = f"{s['roll']:<10}{s['name'][:15]:<16}" + "".join(f"{m:>6}" for m in s["marks"])
        row += f"{total:>7}{percentage:>8.1f}{get_grade(percentage):>7}"
        print(row)


def show_topper():
    if not students:
        print("No students yet.")
        return
    best = max(students, key=lambda s: sum(s["marks"]))
    print(f"Topper: {best['name']} (roll {best['roll']}) "
          f"with {sum(best['marks'])}/{100 * len(SUBJECTS)}")


def save_students():
    with open(FILE_NAME, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "roll"] + SUBJECTS)
        for s in students:
            writer.writerow([s["name"], s["roll"]] + s["marks"])
    print(f"Saved {len(students)} student(s) to {FILE_NAME}.")


def load_students():
    loaded = []
    try:
        with open(FILE_NAME, newline="") as f:
            for row in csv.DictReader(f):
                try:
                    # csv gives back text, so convert the marks to numbers
                    marks = [int(row[subject]) for subject in SUBJECTS]
                    loaded.append({"name": row["name"], "roll": row["roll"], "marks": marks})
                except (KeyError, ValueError, TypeError):
                    continue  # skip a damaged row
    except FileNotFoundError:
        print(f"No saved file found ({FILE_NAME}).")
        return
    students.clear()
    students.extend(loaded)
    print(f"Loaded {len(students)} student(s) from {FILE_NAME}.")


def print_menu():
    print("\n=== Marks Manager ===")
    print("1. Add student")
    print("2. View all students")
    print("3. Show topper")
    print("4. Save to file")
    print("5. Load from file")
    print("6. Exit")


def main():
    try:
        while True:
            print_menu()
            choice = input("Choose an option: ").strip()
            if choice == "1":
                add_student()
            elif choice == "2":
                view_students()
            elif choice == "3":
                show_topper()
            elif choice == "4":
                save_students()
            elif choice == "5":
                load_students()
            elif choice == "6":
                print("Bye!")
                break
            else:
                print("Please enter a number from 1 to 6.")
    except (EOFError, KeyboardInterrupt):
        print("\nBye!")


if __name__ == "__main__":
    main()
