"""
test_tracker.py
---------------
Simple automated tests. Run:  python test_tracker.py
It uses a temporary database, so your real data is never touched.
"""

import os
import tempfile

from expense_tracker import ExpenseTracker

# Create a temporary database file for testing.
temp_folder = tempfile.mkdtemp()
tracker = ExpenseTracker(os.path.join(temp_folder, "test.db"))


def expect_error(function, *arguments):
    """Check that a function raises ValueError."""
    try:
        function(*arguments)
    except ValueError:
        return True
    return False


print("Test 1: Empty database")
assert tracker.get_all_transactions() == []
summary = tracker.get_summary()
assert summary["total_income"] == 0 and summary["total_expenses"] == 0
assert summary["balance"] == 0 and summary["category_totals"] == []
print("  PASS")

print("Test 2: Add income")
id1 = tracker.add_transaction("Monthly allowance", 1500, "allowance", "Income", "2026-12-01")
assert id1 == 1
print("  PASS")

print("Test 3: Add expenses")
id2 = tracker.add_transaction("Lunch", 45.5, "food", "Expense", "2026-12-01")
id3 = tracker.add_transaction("Bus ticket", 20, "Transport", "Expense", "2026-12-02")
id4 = tracker.add_transaction("Dinner", 30, "Food", "Expense", "2026-12-02")
assert len(tracker.get_all_transactions()) == 4
print("  PASS")

print("Test 4: Filter by category (case does not matter)")
assert len(tracker.filter_by_category("FOOD")) == 2
assert len(tracker.filter_by_category("Games")) == 0
print("  PASS")

print("Test 5: Filter by type")
assert len(tracker.filter_by_type("Income")) == 1
assert len(tracker.filter_by_type("Expense")) == 3
print("  PASS")

print("Test 6: Edit amount")
assert tracker.update_amount(id2, 50) is True
assert tracker.update_amount(999, 50) is False        # ID does not exist
rows = tracker.filter_by_category("Food")
assert 50.0 in [row[2] for row in rows]
print("  PASS")

print("Test 7: Edit category")
assert tracker.update_category(id4, "Bills") is True
assert tracker.update_category(999, "Bills") is False
assert len(tracker.filter_by_category("Bills")) == 1
print("  PASS")

print("Test 8: Financial summary")
summary = tracker.get_summary()
assert summary["total_income"] == 1500
assert summary["total_expenses"] == 50 + 20 + 30
assert summary["balance"] == 1400
totals = dict(summary["category_totals"])
assert totals == {"Food": 50, "Transport": 20, "Bills": 30}
print("  PASS")

print("Test 9: Delete transaction")
assert tracker.delete_transaction(id3) is True
assert tracker.delete_transaction(id3) is False        # already deleted
assert len(tracker.get_all_transactions()) == 3
print("  PASS")

print("Test 10: Invalid inputs are rejected")
assert expect_error(tracker.add_transaction, "X", -5, "Food", "Expense", "2026-12-01")
assert expect_error(tracker.add_transaction, "X", 0, "Food", "Expense", "2026-12-01")
assert expect_error(tracker.add_transaction, "X", "abc", "Food", "Expense", "2026-12-01")
assert expect_error(tracker.add_transaction, "X", 5, "Food", "Gift", "2026-12-01")
assert expect_error(tracker.add_transaction, "X", 5, "Food", "Expense", "2026-02-30")
assert expect_error(tracker.add_transaction, "X", 5, "Food", "Expense", "01/12/2026")
assert expect_error(tracker.add_transaction, "", 5, "Food", "Expense", "2026-12-01")
assert expect_error(tracker.add_transaction, "X", 5, "  ", "Expense", "2026-12-01")
assert expect_error(tracker.update_amount, 1, -10)
assert expect_error(tracker.update_category, 1, "")
assert len(tracker.get_all_transactions()) == 3        # nothing bad was saved
print("  PASS")

print("Test 11: SQL injection text is stored safely as plain text")
tracker.add_transaction("x'); DROP TABLE transactions;--", 1, "Food", "Expense", "2026-12-01")
assert len(tracker.get_all_transactions()) == 4
print("  PASS")

print("\nAll tests passed!")
