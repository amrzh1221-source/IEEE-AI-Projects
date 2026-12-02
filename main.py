"""
main.py
-------
The command-line menu. Run this file:  python main.py
"""

from datetime import date

from expense_tracker import ExpenseTracker

LINE = "=" * 40


# ----------------------------------------------------------------------
# Display helpers
# ----------------------------------------------------------------------
def show_menu():
    print()
    print(LINE)
    print("STUDENT EXPENSE TRACKER")
    print()
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View All Transactions")
    print("4. Filter Transactions")
    print("5. Edit Transaction")
    print("6. Delete Transaction")
    print("7. Financial Summary")
    print("8. Exit")
    print()
    print(LINE)


def print_table(rows):
    """Print a list of transactions as a formatted table."""
    if len(rows) == 0:
        print("\nNo transactions found.")
        return

    print()
    print("-" * 70)
    print(f"{'ID':<5}{'Date':<12}{'Title':<20}{'Category':<12}{'Type':<9}{'Amount':>10}")
    print("-" * 70)
    for row in rows:
        trans_id, title, amount, category, trans_type, trans_date = row
        title = title[:18]        # cut long titles so the table stays neat
        category = category[:10]
        print(f"{trans_id:<5}{trans_date:<12}{title:<20}{category:<12}{trans_type:<9}{amount:>10.2f}")
    print("-" * 70)
    print(f"Total records: {len(rows)}")


# ----------------------------------------------------------------------
# Input helpers (each one repeats until the user types a valid value)
# ----------------------------------------------------------------------
def ask_text(message):
    while True:
        text = input(message).strip()
        if text != "":
            return text
        print("Error: this field cannot be empty.")


def ask_amount(message):
    while True:
        text = input(message).strip()
        try:
            amount = float(text)
        except ValueError:
            print("Error: please enter a number (example: 25.50).")
            continue
        if amount <= 0:
            print("Error: amount must be greater than zero.")
            continue
        return amount


def ask_date():
    """Ask for a date. Pressing Enter uses today's date."""
    today = date.today().strftime("%Y-%m-%d")
    while True:
        text = input(f"Date (YYYY-MM-DD) [Enter = {today}]: ").strip()
        if text == "":
            return today
        try:
            # Reuse the validation inside the class.
            return tracker.check_date(text)
        except ValueError as error:
            print("Error:", error)


def ask_id():
    """Ask for a transaction ID (must be a whole number)."""
    while True:
        text = input("Enter transaction ID: ").strip()
        if text.isdigit():
            return int(text)
        print("Error: ID must be a whole number.")


# ----------------------------------------------------------------------
# Menu actions
# ----------------------------------------------------------------------
def add_transaction(trans_type):
    print(f"\n--- Add {trans_type} ---")
    title = ask_text("Description: ")
    amount = ask_amount("Amount: ")
    if trans_type == "Income":
        print("Examples: Salary, Allowance, Gift, Other")
    else:
        print("Examples: Food, Transport, Shopping, Bills, Education")
    category = ask_text("Category: ")
    trans_date = ask_date()

    try:
        new_id = tracker.add_transaction(title, amount, category, trans_type, trans_date)
        print(f"Success: {trans_type} saved with ID {new_id}.")
    except ValueError as error:
        print("Error:", error)


def view_all():
    print("\n--- All Transactions ---")
    print_table(tracker.get_all_transactions())


def filter_transactions():
    print("\n--- Filter Transactions ---")
    print("1. By Category")
    print("2. By Type (Income / Expense)")
    choice = input("Choose 1 or 2: ").strip()

    if choice == "1":
        category = ask_text("Category name: ")
        print_table(tracker.filter_by_category(category))
    elif choice == "2":
        print("1. Income")
        print("2. Expense")
        type_choice = input("Choose 1 or 2: ").strip()
        if type_choice == "1":
            print_table(tracker.filter_by_type("Income"))
        elif type_choice == "2":
            print_table(tracker.filter_by_type("Expense"))
        else:
            print("Error: invalid choice.")
    else:
        print("Error: invalid choice.")


def edit_transaction():
    print("\n--- Edit Transaction ---")
    rows = tracker.get_all_transactions()
    if len(rows) == 0:
        print("No transactions to edit.")
        return
    print_table(rows)

    transaction_id = ask_id()
    print("1. Edit Amount")
    print("2. Edit Category")
    choice = input("Choose 1 or 2: ").strip()

    if choice == "1":
        new_amount = ask_amount("New amount: ")
        if tracker.update_amount(transaction_id, new_amount):
            print("Success: amount updated.")
        else:
            print(f"Error: no transaction with ID {transaction_id}.")
    elif choice == "2":
        new_category = ask_text("New category: ")
        if tracker.update_category(transaction_id, new_category):
            print("Success: category updated.")
        else:
            print(f"Error: no transaction with ID {transaction_id}.")
    else:
        print("Error: invalid choice.")


def delete_transaction():
    print("\n--- Delete Transaction ---")
    rows = tracker.get_all_transactions()
    if len(rows) == 0:
        print("No transactions to delete.")
        return
    print_table(rows)

    transaction_id = ask_id()
    answer = input("Are you sure? This cannot be undone (y/n): ").strip().lower()
    if answer != "y":
        print("Delete cancelled.")
        return

    if tracker.delete_transaction(transaction_id):
        print("Success: transaction deleted.")
    else:
        print(f"Error: no transaction with ID {transaction_id}.")


def show_summary():
    print("\n--- Financial Summary ---")
    summary = tracker.get_summary()
    print(f"Total Income   : {summary['total_income']:.2f}")
    print(f"Total Expenses : {summary['total_expenses']:.2f}")
    print(f"Net Balance    : {summary['balance']:.2f}")

    print("\nSpending per category:")
    if len(summary["category_totals"]) == 0:
        print("  No expenses recorded yet.")
    for category, total in summary["category_totals"]:
        print(f"  {category:<15}{total:>10.2f}")


# ----------------------------------------------------------------------
# Main program loop
# ----------------------------------------------------------------------
def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-8): ").strip()

        if choice == "1":
            add_transaction("Income")
        elif choice == "2":
            add_transaction("Expense")
        elif choice == "3":
            view_all()
        elif choice == "4":
            filter_transactions()
        elif choice == "5":
            edit_transaction()
        elif choice == "6":
            delete_transaction()
        elif choice == "7":
            show_summary()
        elif choice == "8":
            print("\nGoodbye!")
            break
        else:
            print("Error: please choose a number from 1 to 8.")

        input("\nPress Enter to return to the main menu...")


# One tracker object shared by all functions above.
tracker = ExpenseTracker()

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram closed. Goodbye!")
