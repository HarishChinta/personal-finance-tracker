# Personal Finance Tracker

A command-line personal finance management application built with Python using Object-Oriented Programming (OOP) principles and JSON file persistence.

## Features
- **Track Income & Expenses:** Log transactions with amount, category, and automatic date stamping (`YYYY-MM-DD`).
- **View Transaction History:** Display all recorded income and expense entries cleanly.
- **Account Balance Summary:** Automatically calculate total income, total expenses, and remaining balance.
- **Category Breakdown:** Group and total expenses by category to see where money is spent.
- **Delete Transactions:** Remove erroneous entries safely using numbered selection.
- **Persistent Storage:** Automatically saves and loads transactions using a local JSON file (`data/transactions.json`).
- **Input Validation:** Protects against invalid numbers, negative amounts, empty categories, and missing/corrupted files.

## Technologies Used
- **Python 3** (Standard Library: `json`, `os`, `datetime`)
- **pytest** (Unit testing)

## Project Structure
```text
personal-finance-tracker/
├── data/
│   └── transactions.json   # Example JSON data structure
├── tests/
│   └── test_finance_tracker.py    # Automated pytest unit test suite
├── finance_tracker.py             # Core FinanceTracker class (calculations, grouping, JSON save/load)
├── transaction.py                 # Transaction parent class and Income/Expense subclasses
├── main.py                        # CLI menu and user interaction loop
├── .gitignore                     # Excludes .venv, __pycache__, and local data
└── README.md                      # Project documentation
```

## Installation & Setup
1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd personal-finance-tracker
   ```
2. **Create and activate a virtual environment (optional, for running tests):**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install pytest
   ```

## How to Run
Run the application from your terminal:
```bash
python main.py
```

Run the automated test suite:
```bash
python -m pytest -v
```

## Example Output
```text
===================================
Welcome to Personal Finance Tracker
===================================
1. Add Income
2. Add Expense
3. View Transactions
4. View Account Balance
5. View Expenses by Category
6. Delete Transaction
7. Exit

Choose an option: 1
Enter amount: 50000
Enter category: Salary
Income added successfully!
```
