import pytest
from datetime import date
from finance_tracker import FinanceTracker
from transaction import Income, Expense


@pytest.fixture
def populated_tracker():
    """Provides a FinanceTracker pre-loaded with sample income and expenses."""
    tracker = FinanceTracker()
    tracker.add_transaction(Income(50000, "Salary", date(2026, 11, 1)))
    tracker.add_transaction(Income(5000, "Freelance", date(2026, 11, 10)))
    tracker.add_transaction(Expense(2000, "Food", date(2026, 11, 12)))
    tracker.add_transaction(Expense(1500, "Food", date(2026, 11, 15)))
    tracker.add_transaction(Expense(3000, "Rent", date(2026, 11, 20)))
    return tracker


def test_calculate_balance():
    """Your original balance test: 50,000 - 10,000 - 1,000 = 39,000."""
    tracker = FinanceTracker()
    tracker.add_transaction(Income(50000, "Salary", date(2026, 11, 28)))
    tracker.add_transaction(Expense(10000, "Rent", date(2026, 11, 28)))
    tracker.add_transaction(Expense(1000, "Food", date(2026, 11, 28)))

    assert tracker.calculate_balance() == 39000


def test_add_income_and_expense(populated_tracker):
    """Protects against failures when appending Income or Expense objects."""
    assert len(populated_tracker.transactions) == 5
    assert isinstance(populated_tracker.transactions[0], Income)
    assert isinstance(populated_tracker.transactions[2], Expense)


def test_totals_and_balance(populated_tracker):
    """Protects financial accuracy across multiple incomes and expenses."""
    total_income = sum(t.amount for t in populated_tracker.transactions if isinstance(t, Income))
    total_expense = sum(t.amount for t in populated_tracker.transactions if isinstance(t, Expense))

    assert total_income == 55000
    assert total_expense == 6500
    assert populated_tracker.calculate_balance() == 48500


def test_expenses_grouped_by_category(populated_tracker):
    """Protects category aggregation (e.g., two Food expenses summing to 3,500)."""
    grouped = {}
    for t in populated_tracker.transactions:
        if isinstance(t, Expense):
            grouped[t.category] = grouped.get(t.category, 0) + t.amount

    assert grouped == {"Food": 3500, "Rent": 3000}


def test_delete_transaction(populated_tracker):
    """Protects removing a valid transaction by 0-based index."""
    removed = populated_tracker.delete_transaction(0)
    assert removed.category == "Salary"
    assert len(populated_tracker.transactions) == 4


def test_delete_invalid_index(populated_tracker):
    """Protects against out-of-range or negative index deletion bugs."""
    with pytest.raises(IndexError):
        populated_tracker.delete_transaction(99)

    with pytest.raises(IndexError):
        populated_tracker.delete_transaction(-1)


def test_save_and_load_json(populated_tracker, tmp_path):
    """Protects round-trip serialization: objects -> JSON -> reconstructed objects."""
    test_file = tmp_path / "transactions.json"
    populated_tracker.save_to_file(str(test_file))

    reloaded_tracker = FinanceTracker()
    reloaded_tracker.load_from_file(str(test_file))

    assert len(reloaded_tracker.transactions) == 5
    assert isinstance(reloaded_tracker.transactions[0], Income)
    assert isinstance(reloaded_tracker.transactions[-1], Expense)
    assert reloaded_tracker.transactions[-1].category == "Rent"
    assert reloaded_tracker.transactions[-1].date == date(2026, 11, 20)


def test_load_missing_file(tmp_path):
    """Protects first-time startup when the JSON file does not exist yet."""
    missing_file = tmp_path / "does_not_exist.json"
    tracker = FinanceTracker()
    tracker.load_from_file(str(missing_file))

    assert tracker.transactions == []
