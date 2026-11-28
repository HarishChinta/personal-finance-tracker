from datetime import date
from finance_tracker import FinanceTracker  # Update to match your actual module/file names
from transaction import Income, Expense


def test_calculate_balance():
    tracker = FinanceTracker()

    tracker.add_transaction(
        Income(50000, "Salary", date(2026, 11, 28))
    )

    tracker.add_transaction(
        Expense(10000, "Rent", date(2026, 11, 28))
    )

    tracker.add_transaction(
        Expense(1000, "Food", date(2026, 11, 28))
    )

    assert tracker.calculate_balance() == 39000