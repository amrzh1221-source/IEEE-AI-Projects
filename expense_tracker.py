"""
expense_tracker.py
------------------
Contains the ExpenseTracker class. Every method talks to SQLite using
parameterized queries (? placeholders) and closes the connection when done.
"""

from datetime import datetime

from database import DB_NAME, connect_database, create_table


class ExpenseTracker:
    """Manages income and expense transactions stored in SQLite."""

    def __init__(self, db_name=DB_NAME):
        # Save the database file name and make sure the table exists.
        self.db_name = db_name
        create_table(self.db_name)

    # ------------------------------------------------------------------
    # Validation methods (they raise ValueError if the value is invalid)
    # ------------------------------------------------------------------
    def check_amount(self, amount):
        """Return the amount as a positive float, or raise ValueError."""
        try:
            amount = float(amount)
        except (TypeError, ValueError):
            raise ValueError("Amount must be a number.")
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        return amount

    def check_type(self, trans_type):
        """Return 'Income' or 'Expense', or raise ValueError."""
        trans_type = str(trans_type).strip().title()
        if trans_type not in ("Income", "Expense"):
            raise ValueError("Type must be Income or Expense.")
        return trans_type

    def check_date(self, date_text):
        """Return the date as YYYY-MM-DD text, or raise ValueError."""
        try:
            date_object = datetime.strptime(str(date_text).strip(), "%Y-%m-%d")
        except ValueError:
            raise ValueError("Date must be a real date in format YYYY-MM-DD.")
        return date_object.strftime("%Y-%m-%d")

    def check_text(self, text, field_name):
        """Return the text without extra spaces, or raise ValueError if empty."""
        text = str(text).strip()
        if text == "":
            raise ValueError(field_name + " cannot be empty.")
        return text

    # ------------------------------------------------------------------
    # CREATE
    # ------------------------------------------------------------------
    def add_transaction(self, title, amount, category, trans_type, date):
        """Validate the data, then INSERT a new transaction. Returns its ID."""
        title = self.check_text(title, "Title")
        amount = self.check_amount(amount)
        category = self.check_text(category, "Category").title()
        trans_type = self.check_type(trans_type)
        date = self.check_date(date)

        connection = connect_database(self.db_name)
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO transactions (title, amount, category, type, date) "
            "VALUES (?, ?, ?, ?, ?)",
            (title, amount, category, trans_type, date),
        )
        connection.commit()
        new_id = cursor.lastrowid
        connection.close()
        return new_id

    # ------------------------------------------------------------------
    # READ
    # ------------------------------------------------------------------
    def get_all_transactions(self):
        """Return a list of all transactions (newest first)."""
        connection = connect_database(self.db_name)
        cursor = connection.cursor()
        cursor.execute(
            "SELECT id, title, amount, category, type, date "
            "FROM transactions ORDER BY date DESC, id DESC"
        )
        rows = cursor.fetchall()
        connection.close()
        return rows

    def filter_by_category(self, category):
        """Return transactions that belong to the given category."""
        category = self.check_text(category, "Category").title()
        connection = connect_database(self.db_name)
        cursor = connection.cursor()
        cursor.execute(
            "SELECT id, title, amount, category, type, date "
            "FROM transactions WHERE category = ? ORDER BY date DESC, id DESC",
            (category,),
        )
        rows = cursor.fetchall()
        connection.close()
        return rows

    def filter_by_type(self, trans_type):
        """Return only Income or only Expense transactions."""
        trans_type = self.check_type(trans_type)
        connection = connect_database(self.db_name)
        cursor = connection.cursor()
        cursor.execute(
            "SELECT id, title, amount, category, type, date "
            "FROM transactions WHERE type = ? ORDER BY date DESC, id DESC",
            (trans_type,),
        )
        rows = cursor.fetchall()
        connection.close()
        return rows

    # ------------------------------------------------------------------
    # UPDATE
    # ------------------------------------------------------------------
    def update_amount(self, transaction_id, new_amount):
        """Change the amount. Returns True if the ID exists, otherwise False."""
        new_amount = self.check_amount(new_amount)
        connection = connect_database(self.db_name)
        cursor = connection.cursor()
        cursor.execute(
            "UPDATE transactions SET amount = ? WHERE id = ?",
            (new_amount, transaction_id),
        )
        connection.commit()
        found = cursor.rowcount > 0   # rowcount = number of rows changed
        connection.close()
        return found

    def update_category(self, transaction_id, new_category):
        """Change the category. Returns True if the ID exists, otherwise False."""
        new_category = self.check_text(new_category, "Category").title()
        connection = connect_database(self.db_name)
        cursor = connection.cursor()
        cursor.execute(
            "UPDATE transactions SET category = ? WHERE id = ?",
            (new_category, transaction_id),
        )
        connection.commit()
        found = cursor.rowcount > 0
        connection.close()
        return found

    # ------------------------------------------------------------------
    # DELETE
    # ------------------------------------------------------------------
    def delete_transaction(self, transaction_id):
        """Delete a transaction forever. Returns True if it existed."""
        connection = connect_database(self.db_name)
        cursor = connection.cursor()
        cursor.execute("DELETE FROM transactions WHERE id = ?", (transaction_id,))
        connection.commit()
        found = cursor.rowcount > 0
        connection.close()
        return found

    # ------------------------------------------------------------------
    # SUMMARY
    # ------------------------------------------------------------------
    def get_summary(self):
        """Return total income, total expenses, balance and spending per category."""
        connection = connect_database(self.db_name)
        cursor = connection.cursor()

        # Total income (COALESCE returns 0 when there are no rows)
        cursor.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM transactions WHERE type = ?",
            ("Income",),
        )
        total_income = cursor.fetchone()[0]

        # Total expenses
        cursor.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM transactions WHERE type = ?",
            ("Expense",),
        )
        total_expenses = cursor.fetchone()[0]

        # Spending per category (expenses only)
        cursor.execute(
            "SELECT category, SUM(amount) FROM transactions "
            "WHERE type = ? GROUP BY category ORDER BY SUM(amount) DESC",
            ("Expense",),
        )
        category_totals = cursor.fetchall()
        connection.close()

        return {
            "total_income": total_income,
            "total_expenses": total_expenses,
            "balance": total_income - total_expenses,
            "category_totals": category_totals,
        }
