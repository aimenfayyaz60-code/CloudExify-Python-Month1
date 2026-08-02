#NAME: Aimen Fiaz
#Registration No: CX-INT-2026-PY-0389


CloudExify Expense Tracker
A simple command-line expense tracking application built in Python as part of the CloudExify Python Internship (Month 1, Project 1).
Author: Aimen Fiaz
Registration No: CX-INT-2026-PY-0389
Overview
This program lets a user record daily expenses, view them, summarize spending by category, filter by category, and delete entries — all through a menu-driven terminal interface. Data is saved to a local text file (expenses.txt) so expenses persist between runs.
Features
Add Expense — Enter a description, an amount (in PKR), and choose a category from a fixed list (Food, Transport, Shopping, Bills, Other). Each expense is auto-assigned a unique ID.
View All Expenses — Displays every recorded expense in a formatted table (ID, description, category, amount), along with a running total.
Category Summary — Groups all expenses by category and shows the total spent per category, along with what percentage of overall spending each category represents.
Filter by Category — Lets the user search and view only the expenses belonging to a specific category, with a subtotal.
Delete Expense — Displays all expenses, then lets the user delete a specific one by ID, with a confirmation prompt before deleting.
Save Expenses — Manually saves the current list of expenses to expenses.txt without exiting the program.
Save & Exit — Saves all expenses and closes the program.
How It Works
All expenses are stored in memory as a list of dictionaries (id, description, amount, category) while the program is running.
On startup, the program automatically loads any previously saved expenses from expenses.txt.
On exit (or when choosing "Save Expenses"), the current list is written back to expenses.txt in a simple comma-separated format.
Input validation is built in: the program will keep asking if you enter a non-numeric amount, a negative amount, or an invalid category number.
How to Run
Make sure Python is installed.
Open this folder in VS Code (or any terminal).
Run:
python expense_tracker.py
Follow the on-screen menu (options 1–7) to add, view, summarize, filter, delete, or save expenses