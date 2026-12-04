import sqlite3
from pathlib import Path

db_path = Path(__file__).parent / "database.db"  # sets the path that the database is/will be stored for now

connection = sqlite3.connect(db_path)  # connects the database to the code or creates it if it doesn't exist yet
cursor = connection.cursor()
# foreign keys are off by default in SQLite and must be enabled per connection.
cursor.execute("PRAGMA foreign_keys = ON")


def add_user(username, password_hash, access):
    cursor.execute("INSERT INTO users VALUES (NULL, ?, ?, ?)", (username, password_hash, access))
    connection.commit()

def remove_user(id):
    cursor.execute("DELETE FROM users WHERE id = ?", (id,))
    connection.commit()