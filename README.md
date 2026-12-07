# CLI Expense Tracker

A lightweight, terminal-based personal expense tracker built in Python with persistent CSV storage, category-wise aggregation, and input validation.

## Features
* **Persistent CSV Storage:** Automatically initializes `expenses.csv` with headers (`Date`, `Category`, `Amount`, `Note`) and appends daily entries without overwriting past records.
* **Automatic Date & Input Normalization:** Logs the current system date automatically (`YYYY-MM-DD`) and standardizes category names using `.strip().title()` to prevent duplicate categories from casing typos.
* **Spending Summary & Breakdown:** Parses saved records to calculate overall total expenditure and category-by-category totals.
* **Crash-Resistant Validation:** Uses `try-except` blocks and loop guards to reject non-numeric inputs, zero/negative amounts, and invalid menu selections.

## Tech Stack
* **Language:** Python 3
* **Standard Libraries:** `csv`, `os`, `datetime`

## How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/shrudul/cli-expense-tracker.git](https://github.com/shrudul/cli-expense-tracker.git)
   cd cli-expense-tracker
