# grade_system.py
# CloudExify Python Internship — Month 1 Project 2
# Student Grade Management System
#AIMEN FIAZ
#REG NO: CX-INT-2026-PY-0389

import csv
import os

# ---------------------------------------------------------
# CONFIG / GLOBAL STATE
# ---------------------------------------------------------
SUBJECTS = ["Math", "Physics", "English", "Computer", "Urdu"]
PASS_MARK = 50  # Minimum average to pass
FILENAME = "students.csv"

students = []
next_id = 1


def get_next_id():
    global next_id
    current = next_id
    next_id += 1
    return current


def calc_average(grades_dict):
    """Return the average of a grades dictionary's values."""
    if not grades_dict:
        return 0.0
    return sum(grades_dict.values()) / len(grades_dict)


# ---------------------------------------------------------
# STEP 2 — ADD STUDENT
# ---------------------------------------------------------
def add_student():
    print("\n--- ADD NEW STUDENT ---")
    name = input("Student Name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return

    # Check for duplicate (case insensitive)
    for s in students:
        if s["name"].lower() == name.lower():
            print(f"Student '{name}' already exists!")
            return

    # Enter grades for all subjects
    grades = {}
    print(f"\nEnter grades for {name}:")
    for subject in SUBJECTS:
        while True:
            try:
                grade = float(input(f"  {subject}: "))
                if 0 <= grade <= 100:
                    grades[subject] = grade
                    break
                print("  Grade must be 0-100!")
            except ValueError:
                print("  Please enter a valid number!")

    student = {
        "id": get_next_id(),
        "name": name,
        "grades": grades
    }
    students.append(student)

    avg = calc_average(grades)
    status = "PASS" if avg >= PASS_MARK else "FAIL"
    print(f"\n✔ Added {name} | Average: {avg:.1f} | {status}")


# ---------------------------------------------------------
# STEP 3 — VIEW ALL STUDENTS
# ---------------------------------------------------------
def view_all_students():
    if not students:
        print("\nNo students yet!")
        return

    print("\n--- ALL STUDENTS ---")
    print(f"{'ID':<5} {'Name':<20} ", end="")
    for sub in SUBJECTS:
        print(f"{sub[:5]:<7}", end="")
    print(f"{'Avg':<8} {'Status'}")
    print("-" * 75)

    for s in students:
        avg = calc_average(s["grades"])
        status = "PASS" if avg >= PASS_MARK else "FAIL"
        print(f"{s['id']:<5} {s['name']:<20} ", end="")
        for sub in SUBJECTS:
            grade = s["grades"].get(sub, 0)
            print(f"{grade:<7.1f}", end="")
        print(f"{avg:<8.1f} {status}")


# ---------------------------------------------------------
# STEP 4 — CLASS REPORT AND RANKING
# ---------------------------------------------------------
def get_rankings():
    """Return list of (name, avg) sorted descending by avg."""
    ranked = []
    for s in students:
        avg = calc_average(s["grades"])
        ranked.append((s["name"], avg))
    ranked.sort(key=lambda x: x[1], reverse=True)
    return ranked


def class_report():
    if not students:
        print("\nNo students to report!")
        return

    ranked = get_rankings()

    all_avgs = [r[1] for r in ranked]
    class_avg = sum(all_avgs) / len(all_avgs)
    highest = max(all_avgs)
    lowest = min(all_avgs)
    passed = sum(1 for avg in all_avgs if avg >= PASS_MARK)
    failed = len(all_avgs) - passed

    print("\n=== CLASS REPORT ===")
    print(f"Total Students : {len(students)}")
    print(f"Class Average  : {class_avg:.2f}")
    print(f"Highest Average: {highest:.2f}")
    print(f"Lowest Average : {lowest:.2f}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")

    print("\n--- RANKINGS ---")
    for rank, (name, avg) in enumerate(ranked, 1):
        medal = "🥇" if rank == 1 else "🥈" if rank == 2 else "🥉" if rank == 3 else "  "
        print(f" {rank}. {medal} {name:<20} {avg:.2f}")


# ---------------------------------------------------------
# STEP 5 — CSV SAVE / LOAD
# ---------------------------------------------------------
def save_to_csv():
    with open(FILENAME, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Name"] + SUBJECTS)
        for s in students:
            row = [s["id"], s["name"]]
            for sub in SUBJECTS:
                row.append(s["grades"].get(sub, 0))
            writer.writerow(row)
    print(f"✔ Saved {len(students)} students to {FILENAME}")


def load_from_csv():
    global next_id
    if not os.path.exists(FILENAME):
        return  # No file yet

    with open(FILENAME, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            grades = {}
            for sub in SUBJECTS:
                grades[sub] = float(row[sub])
            student = {
                "id": int(row["ID"]),
                "name": row["Name"],
                "grades": grades
            }
            students.append(student)
            next_id = max(next_id, int(row["ID"]) + 1)
    print(f"✔ Loaded {len(students)} students from file")


# ---------------------------------------------------------
# STEP 6 — SEARCH STUDENT
# ---------------------------------------------------------
def search_student():
    if not students:
        print("\nNo students yet!")
        return

    print("\n--- SEARCH STUDENT ---")
    name = input("Enter name to search: ").strip()
    if not name:
        print("Name cannot be empty!")
        return

    found = None
    for s in students:
        if s["name"].lower() == name.lower():
            found = s
            break

    if not found:
        print(f"✘ No student named '{name}' found.")
        return

    avg = calc_average(found["grades"])
    status = "PASS" if avg >= PASS_MARK else "FAIL"

    # Determine rank within the class
    ranked = get_rankings()
    rank = next(i for i, (n, _) in enumerate(ranked, 1) if n == found["name"])

    print(f"\n--- GRADE CARD: {found['name']} (ID: {found['id']}) ---")
    for subject, grade in found["grades"].items():
        print(f"  {subject:<12}: {grade:.1f}")
    print("-" * 30)
    print(f"  Average     : {avg:.2f}")
    print(f"  Status      : {status}")
    print(f"  Class Rank  : {rank} / {len(students)}")


# ---------------------------------------------------------
# STEP 6 — EDIT GRADES
# ---------------------------------------------------------
def edit_grades():
    if not students:
        print("\nNo students yet!")
        return

    print("\n--- EDIT GRADES ---")
    print(f"{'ID':<5} {'Name'}")
    print("-" * 25)
    for s in students:
        print(f"{s['id']:<5} {s['name']}")

    try:
        student_id = int(input("\nEnter Student ID to edit: "))
    except ValueError:
        print("Invalid ID!")
        return

    target = None
    for s in students:
        if s["id"] == student_id:
            target = s
            break

    if not target:
        print(f"✘ No student with ID {student_id} found.")
        return

    print(f"\nCurrent grades for {target['name']}:")
    for subject, grade in target["grades"].items():
        print(f"  {subject:<12}: {grade:.1f}")

    subject = input(f"\nWhich subject to update ({'/'.join(SUBJECTS)}): ").strip()

    # Case-insensitive subject match
    matched_subject = None
    for sub in SUBJECTS:
        if sub.lower() == subject.lower():
            matched_subject = sub
            break

    if not matched_subject:
        print(f"✘ '{subject}' is not a valid subject.")
        return

    while True:
        try:
            new_grade = float(input(f"Enter new grade for {matched_subject} (0-100): "))
            if 0 <= new_grade <= 100:
                break
            print("Grade must be 0-100!")
        except ValueError:
            print("Please enter a valid number!")

    old_grade = target["grades"][matched_subject]
    target["grades"][matched_subject] = new_grade
    new_avg = calc_average(target["grades"])

    print(f"\n✔ Updated {target['name']}'s {matched_subject}: "
          f"{old_grade:.1f} → {new_grade:.1f}")
    print(f"  New Average: {new_avg:.2f}")


# ---------------------------------------------------------
# EXTRA — DELETE STUDENT (needed for test case coverage)
# ---------------------------------------------------------
def delete_student():
    if not students:
        print("\nNo students yet!")
        return

    print("\n--- DELETE STUDENT ---")
    print(f"{'ID':<5} {'Name'}")
    print("-" * 25)
    for s in students:
        print(f"{s['id']:<5} {s['name']}")

    try:
        student_id = int(input("\nEnter Student ID to delete: "))
    except ValueError:
        print("Invalid ID!")
        return

    for i, s in enumerate(students):
        if s["id"] == student_id:
            confirm = input(f"Delete '{s['name']}'? (y/n): ").strip().lower()
            if confirm == "y":
                students.pop(i)
                print(f"✔ Student '{s['name']}' removed.")
            else:
                print("Cancelled.")
            return

    print(f"✘ No student with ID {student_id} found.")


# ---------------------------------------------------------
# MAIN MENU
# ---------------------------------------------------------
def print_menu():
    print("\n" + "=" * 40)
    print("   STUDENT GRADE MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add Student")
    print("2. View All Students")
    print("3. Class Report & Rankings")
    print("4. Search Student")
    print("5. Edit Grades")
    print("6. Delete Student")
    print("7. Save to CSV")
    print("8. Load from CSV")
    print("9. Exit")
    print("=" * 40)


def main():
    load_from_csv()  # Auto-load existing data on startup

    while True:
        print_menu()
        choice = input("Choose an option (1-9): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_all_students()
        elif choice == "3":
            class_report()
        elif choice == "4":
            search_student()
        elif choice == "5":
            edit_grades()
        elif choice == "6":
            delete_student()
        elif choice == "7":
            save_to_csv()
        elif choice == "8":
            students.clear()
            load_from_csv()
        elif choice == "9":
            save = input("Save before exiting? (y/n): ").strip().lower()
            if save == "y":
                save_to_csv()
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()
