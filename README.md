# Student Expense Tracker

A beginner-friendly command-line application that helps students manage their daily income and expenses.
Built with **Python**, **Object-Oriented Programming**, and **SQLite** (`sqlite3`) for an Object-Oriented Python and SQLite course capstone project.

## Features

- Add income and expense transactions
- View all transactions in a formatted table
- Filter by category or by type (Income / Expense)
- Edit the amount or category of a transaction (by ID)
- Delete a transaction permanently (by ID)
- Financial summary: total income, total expenses, net balance, spending per category
- Input validation (positive amounts, real dates, valid types) without crashing

## Project Structure

```
Student-Expense-Tracker/
├── main.py              # Menu and user input
├── database.py          # SQLite connection and table creation
├── expense_tracker.py   # ExpenseTracker class (all database operations)
├── README.md
└── requirements.txt
```

The database file `expenses.db` is created automatically the first time you run the program.

## Data Model

| Field    | Type    | Description                           |
|----------|---------|---------------------------------------|
| id       | INTEGER | Primary key, auto-increment           |
| title    | TEXT    | Description of the transaction        |
| amount   | REAL    | Positive number                       |
| category | TEXT    | Food, Transport, Bills, Salary, ...   |
| type     | TEXT    | `Income` or `Expense`                 |
| date     | TEXT    | Format `YYYY-MM-DD`                   |

## How to Run (Visual Studio Code)

1. Install Python 3 from https://www.python.org (tick "Add Python to PATH").
2. Open VS Code → **File → Open Folder** → choose `Student-Expense-Tracker`.
3. Open the terminal: **Terminal → New Terminal**.
4. Run:
   ```
   python main.py
   ```
   (On some systems use `python3 main.py`.)

No packages need to be installed.

## Technical Notes

- All SQL queries use `?` placeholders (parameterized queries) to prevent SQL injection.
- `commit()` is called after every INSERT, UPDATE and DELETE.
- Each method opens a connection and closes it when finished.
- The table is created with `CREATE TABLE IF NOT EXISTS`, including `CHECK` rules for amount and type.
- Validation exists in two layers: the menu asks again on bad input, and the `ExpenseTracker` class rejects invalid data.

## Example Output

```
========================================
STUDENT EXPENSE TRACKER

1. Add Income
2. Add Expense
...
8. Exit

========================================
Choose an option (1-8): 7

--- Financial Summary ---
Total Income   : 1500.00
Total Expenses : 125.50
Net Balance    : 1374.50
```
