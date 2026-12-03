import sqlite3
from pathlib import Path

db_path = Path(__file__).parent / "database.db"  # sets the path that the database is/will be stored for now
#db_path.unlink(missing_ok=True)  # start from a clean db; no error if it doesn't exist yet

connection = sqlite3.connect(db_path)  # connects the database to the code or creates it if it doesn't exist yet
cursor = connection.cursor()
# foreign keys are off by default in SQLite and must be enabled per connection.
cursor.execute("PRAGMA foreign_keys = ON")

def create_access_levels_table():
    # Roles a user can hold (e.g. admin, picker), referenced by users.access_id.
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS access (
    access_id INTEGER PRIMARY KEY,
    access_name TEXT
    )""")

    # adds "developer" access level
    # adds "admin" access level

def create_users_table():
    # One account per username; access_id must match a row in access.
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    username TEXT NOT NULL UNIQUE COLLATE NOCASE,
    password_hash TEXT NOT NULL,
    access_id INTEGER NOT NULL REFERENCES access(access_id)
    )""")

#def add_user():