# Personal Expense Tracker

A Python desktop application for recording expenses, grouping them by category, and calculating total spending.

## Features
- Add expenses with description, amount, category and today's date.
- View expenses in a table.
- Delete a selected expense.
- Automatically stores records in `expenses.csv`.
- Displays the total of all recorded expenses.

## Requirements
- Python 3.9+
- Tkinter and CSV modules (Python standard library)

## Run
```bash
python main.py
```

## Prototype / user flow
1. Enter a description, for example `Bus fare`.
2. Enter an amount, choose a category, and click **Add expense**.
3. Review the record in the table and the updated total.
4. Select a row and click **Delete selected** to remove it.

## Project structure
- `main.py` — GUI and expense logic
- `expenses.csv` — created automatically when the first expense is saved

## Concepts demonstrated
Tkinter widgets, input validation, dates, CSV read/write, loops, functions and numeric calculations.

## Future improvements
Add monthly reports, category-wise charts, edit functionality and export options.
