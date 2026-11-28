from transaction import Income, Expense
import json
import os
from datetime import date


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
    
    def transaction_to_dict(self, transaction):
        if isinstance(transaction, Income):
            transaction_type = "income"
        elif isinstance(transaction, Expense):
            transaction_type = "expense"
        else:
            raise TypeError("Unknown transaction type.")

        return {
            "type": transaction_type,
            "amount": transaction.amount,
            "category": transaction.category,
            "date": transaction.date.isoformat()
        }


    def save_to_file(self, filename="data/transactions.json"):
        # Ensure the parent folder (e.g., "data/") exists before writing
        folder = os.path.dirname(filename)
        if folder:
            os.makedirs(folder, exist_ok=True)

        # 1–3. Loop through self.transactions and convert each to a dictionary
        data = []
        for transaction in self.transactions:
            data.append(self.transaction_to_dict(transaction))

        # 4–5. Open the file in write mode and save with json.dump()
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)


    def load_from_file(self, filename="data/transactions.json"):
        try:
            with open(filename, "r", encoding="utf-8") as file:
                data = json.load(file)

            self.transactions = []  # Start fresh before loading saved items

            for item in data:
                amount = item["amount"]
                category = item["category"]
                trans_date = date.fromisoformat(item["date"])
                trans_type = item["type"].lower()

                if trans_type == "income":
                    trans = Income(amount, category, trans_date)
                elif trans_type == "expense":
                    trans = Expense(amount, category, trans_date)
                else:
                    continue  # Skip unknown types safely

                self.transactions.append(trans)

        except FileNotFoundError:
            # File doesn't exist yet on first run; keep transactions empty
            self.transactions = []
        except json.JSONDecodeError:
            # File is empty or corrupted; start with an empty list safely
            print("Warning: Saved data file was empty or corrupted. Starting fresh.")
            self.transactions = []
