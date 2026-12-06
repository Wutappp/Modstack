# CSE 111 - Checkpoint 3
# ModStack Database Connection

import sqlite3
from pathlib import Path

# Database file location
DB_PATH = Path(__file__).resolve().parent / "Checkpoint3-dbase.sqlite3"


def connect_db():
    """Connect to the ModStack SQLite database."""

    conn = sqlite3.connect(DB_PATH)

    # Enable foreign key constraints
    conn.execute("PRAGMA foreign_keys = ON")

    # Allow access to columns by name
    conn.row_factory = sqlite3.Row

    return conn


def test_connection():
    """Verify the database connection and existing tables."""

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
        ORDER BY name
    """)

    tables = cursor.fetchall()

    print("Database connected successfully!")
    print("\nAvailable tables:")

    for table in tables:
        print(table["name"])

    conn.close()


if __name__ == "__main__":
    test_connection()