"""
database.py
-----------
This file handles the SQLite database connection and table creation.
"""

import os
import sqlite3

# The database file will be created next to this file automatically.
DB_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.db")


def connect_database(db_name=DB_NAME):
    """Open a connection to the database file (it is created if missing)."""
    connection = sqlite3.connect(db_name)
    return connection


def create_table(db_name=DB_NAME):
    """Create the transactions table if it does not exist yet."""
    connection = connect_database(db_name)
    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS transactions (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            title    TEXT NOT NULL,
            amount   REAL NOT NULL CHECK (amount > 0),
            category TEXT NOT NULL,
            type     TEXT NOT NULL CHECK (type IN ('Income', 'Expense')),
            date     TEXT NOT NULL
        )
        """
    )

    connection.commit()   # save the change
    connection.close()    # always close the connection
