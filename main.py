
from transaction import Income, Expense
from finance_tracker import FinanceTracker
from datetime import date


def main():
    tracker = FinanceTracker()
    tracker.load_from_file()

    while True:
        print("""
===================================
Welcome to Personal Finance Tracker
===================================
1. Add Income
2. Add Expense
3. View Transactions
4. View Account Balance
5. View Expenses by Category
6. Delete a Transaction
7. Exit
""")

        choice = input("Choose an option: ")

        if choice == "1":
            while True:
                try:
                    amount = float(input("Enter amount: "))
                    if amount <= 0:
                        raise ValueError("Amount must be greater than zero.")
                    break
                except ValueError:
                    print("Please enter a valid amount.")

            while True:
                category = input("Enter category: ").strip()
                if category:
                    break
                print("Category cannot be empty.")

            transaction = Income(amount, category, date.today())
            tracker.add_transaction(transaction)
            tracker.save_to_file()  # Save immediately after adding income
            print("Income added successfully!")

        elif choice == "2":
            while True:
                try:
                    amount = float(input("Enter amount: "))
                    if amount <= 0:
                        raise ValueError("Amount must be greater than zero.")
                    break
                except ValueError:
                    print("Please enter a valid amount.")

            while True:
                category = input("Enter category: ").strip()
                if category:
                    break
                print("Category cannot be empty.")

            transaction = Expense(amount, category, date.today())
            tracker.add_transaction(transaction)
            tracker.save_to_file()  # Save immediately after adding expense
            print("Expense added successfully!") 
            
               
        elif choice == "3":
            print("\nAll Transactions:")
            tracker.show_transactions()

        elif choice == "4":
            print("\nAccount Summary")
            print("Total Income:", tracker.calculate_total_income())
            print("Total Expenses:", tracker.calculate_total_expenses())
            print("Balance:", tracker.calculate_balance())

        elif choice == "5":
            print("\nExpenses by Category:")

            category_totals = tracker.expenses_by_category()

            if not category_totals:
                print("No expenses recorded.")
            else:
                for category, amount in category_totals.items():
                    print(f"{category}: ₹{amount}")


        elif choice == "6":
            if not tracker.transactions:
                print("No transactions to delete.")
                continue

            for number, t in enumerate(tracker.transactions, start=1):
                print(f"{number}. {t}")

            while True:
                user_input = input("Enter transaction number to delete (or 'c' to cancel): ").strip().lower()
                if user_input == "c":
                    print("Deletion cancelled.")
                    break

                try:
                    index = int(user_input) - 1
                    removed = tracker.delete_transaction(index)
                    tracker.save_to_file()  # Save immediately deleting transaction
                    print(f"Deleted: {removed}")
                    break
                except (ValueError, IndexError):
                    print(f"Please enter a number between 1 and {len(tracker.transactions)}.")


        elif choice == "7":
            confirm = input("Do you really want to exit? (Y/N): ").strip().lower()
            if confirm in ("y", "yes"):
                print("Thank you for using Personal Finance Tracker!")
                break


        else:
            print("Invalid option. Please choose 1 to 7.")


if __name__ == "__main__":
    main()
