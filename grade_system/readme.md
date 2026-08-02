#Student Grade Management System
#name: aimen fiaz
#reg no:CX-INT-2026-PY-0389

A command-line Python program for managing student records: adding students,
recording grades across subjects, viewing formatted reports, ranking the
class, editing/deleting records, and saving/loading data to CSV.

Built as Month 1 — Project 2 for the CloudExify Python Internship.

---

#How to Run

```
python grade_system.py
```

(On some systems it's `python3 grade_system.py`.) The program loads
`students.csv` automatically on startup if it exists, and shows a menu
of options 1–9.

---

#Features Implemented

- **Add Student** — enters a name and a grade (0–100) for each subject,
  with input validation and duplicate-name checking.
- **View All Students** — clean, aligned table showing every subject
  grade, average, and PASS/FAIL status.
- **Class Report & Rankings** — class average, highest/lowest average,
  pass/fail counts, and students ranked highest to lowest with
  medal icons for the top 3.
- **Search Student** — case-insensitive name lookup, showing full grade
  card, average, status, and class rank.
- **Edit Grades** — pick a student by ID, pick a subject, enter a new
  validated grade; shows old vs. new value and updated average.
- **Delete Student** — remove a student by ID with a confirmation prompt.
- **Save to CSV** — writes all student records to `students.csv`.
- **Load from CSV** — reads records back in, restores `next_id` correctly
  so new students don't collide with existing IDs.

---

#Sample Output

```
========================================
   STUDENT GRADE MANAGEMENT SYSTEM
========================================
1. Add Student
2. View All Students
3. Class Report & Rankings
4. Search Student
5. Edit Grades
6. Delete Student
7. Save to CSV
8. Load from CSV
9. Exit
========================================
Choose an option (1-9): 1

--- ADD NEW STUDENT ---
Student Name: Ahmed Khan

Enter grades for Ahmed Khan:
  Math: 85
  Physics: 78
  English: 92
  Computer: 88
  Urdu: 75

✔ Added Ahmed Khan | Average: 83.6 | PASS
```

**View All Students** (after adding Ahmed Khan, Sara Ali, Bilal Khan):

```
--- ALL STUDENTS ---
ID    Name                 Math   Physi  Engli  Compu  Urdu   Avg      Status
---------------------------------------------------------------------------
1     Ahmed Khan           85.0   78.0   92.0   88.0   75.0   83.6     PASS
2     Sara Ali             90.0   65.0   70.0   60.0   55.0   68.0     PASS
3     Bilal Khan           40.0   45.0   30.0   50.0   35.0   40.0     FAIL
```

**Class Report & Rankings:**

```
=== CLASS REPORT ===
Total Students : 3
Class Average  : 63.87
Highest Average: 83.60
Lowest Average : 40.00
Passed         : 2
Failed         : 1

--- RANKINGS ---
 1. 🥇 Ahmed Khan           83.60
 2. 🥈 Sara Ali             68.00
 3. 🥉 Bilal Khan           40.00
```

**Search Student:**

```
--- SEARCH STUDENT ---
Enter name to search: Ahmed Khan

--- GRADE CARD: Ahmed Khan (ID: 1) ---
  Math        : 85.0
  Physics     : 78.0
  English     : 92.0
  Computer    : 88.0
  Urdu        : 75.0
------------------------------
  Average     : 83.60
  Status      : PASS
  Class Rank  : 1 / 3
```

**Edit Grades:**

```
--- EDIT GRADES ---
ID    Name
-------------------------
1     Ahmed Khan
2     Sara Ali
3     Bilal Khan

Enter Student ID to edit: 1

Current grades for Ahmed Khan:
  Math        : 85.0
  Physics     : 78.0
  English     : 92.0
  Computer    : 88.0
  Urdu        : 75.0

Which subject to update (Math/Physics/English/Computer/Urdu): Math
Enter new grade for Math (0-100): 95

✔ Updated Ahmed Khan's Math: 85.0 → 95.0
  New Average: 85.60
```

**Save to CSV:**

```
✔ Saved 3 students to students.csv
```

---

##Challenges Faced and How They Were Solved

1. **Invalid or out-of-range grade input.**
   Users can type letters or numbers outside 0–100. Solved with a
   `while True` loop around `float(input(...))` wrapped in `try/except
   ValueError`, combined with a range check (`0 <= grade <= 100`) that
   re-prompts until valid input is given, instead of crashing.

2. **Duplicate students.**
   Since names are the natural identifier for lookup, two students
   with the same name would break search/edit. Solved by checking
   `s["name"].lower() == name.lower()` against the existing list before
   adding a new record.

3. **Keeping IDs consistent after loading from CSV.**
   If `next_id` always started at 1, reloading data and adding a new
   student could create a duplicate ID. Solved by updating `next_id`
   to `max(next_id, loaded_id + 1)` while reading each CSV row, so new
   students always get an ID higher than anything on file.

4. **Computing rank without storing rank on the student object.**
   Rank changes depending on the whole class, not just one student, so
   storing it on the dictionary would go stale. Solved by computing
   rankings fresh (`get_rankings()`) every time they're needed —
   search, report, etc. — using `sorted(..., key=..., reverse=True)`.

5. **Aligning a variable-width table.**
   Long subject names would break the fixed-width table columns.
   Solved with f-string alignment specifiers (`{sub[:5]:<7}`) — slicing
   subject names to 5 characters and left-padding to a fixed width.

---

##Hardest Part to Implement

The **ranking and class-report logic** was the hardest part. Unlike the
add/view functions, which just operate on one record at a time, ranking
depends on *all* students at once and has to be recalculated correctly
every time the data changes — not stored as a static value. Getting the
tie-breaking and sort direction right (`reverse=True` so the highest
average comes first), and then reusing the same ranking function inside
`search_student()` so a searched student's rank stays consistent with
the class report, took the most care. It was also the step where the
nested-dictionary structure (`student["grades"]`) had to be unpacked
correctly with `sum()`/`len()` before sorting on it — a small mistake
there (e.g. sorting on the dictionary instead of the calculated average)
would have silently produced the wrong order rather than crashing.

---

##What I Would Add With More Time

- **Multiple subjects per term / semester tracking**, so grade history
  isn't overwritten each time — currently one grade per subject only.
- **Weighted grades** (e.g. midterm 30%, final 50%, assignments 20%)
  instead of a flat average.
- **Export the class report to CSV or PDF**, not just raw student data.
- **Input from a CSV in bulk** (add many students at once instead of
  one at a time through the menu).
- **Unit tests** (`pytest`) for `calc_average()`, `get_rankings()`, and
  CSV round-tripping, to catch regressions automatically.
- **A simple GUI or web front end** (e.g. Tkinter or Flask) instead of
  the terminal menu, to make it usable by non-technical staff.
