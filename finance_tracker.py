from transaction import Income, Expense


class FinanceTracker:
    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction):
        if not isinstance(transaction, (Income, Expense)):
            raise TypeError("Only Income or Expense objects are allowed.")

        self.transactions.append(transaction)

    def calculate_total_income(self):
        total_income = 0

        for transaction in self.transactions:
            if isinstance(transaction, Income):
                total_income += transaction.amount

        return total_income

    def calculate_total_expenses(self):
        total_expenses = 0

        for transaction in self.transactions:
            if isinstance(transaction, Expense):
                total_expenses += transaction.amount

        return total_expenses

    def calculate_balance(self):
        total_income = self.calculate_total_income()
        total_expenses = self.calculate_total_expenses()

        return total_income - total_expenses

    def expenses_by_category(self):
        totals_by_category = {}

        for transaction in self.transactions:
            if isinstance(transaction, Expense):
                category = transaction.category

                totals_by_category[category] = (
                    totals_by_category.get(category, 0)
                    + transaction.amount
                )

        return totals_by_category

    def show_transactions(self):
        if not self.transactions:
            print("No transactions recorded.")
            return

        for transaction in self.transactions:
            transaction.display()
            print("-" * 30)

    def delete_transaction(self, index):
        """Removes and returns the transaction at the given 0-based index."""
        if 0 <= index < len(self.transactions):
            return self.transactions.pop(index)
        raise IndexError("Transaction number out of range.")