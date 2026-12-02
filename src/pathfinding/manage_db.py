import sqlite3
import subprocess
from pathlib import Path

subprocess.run("rm -f ~/dev/pathfinding/src/pathfinding/database.db", shell=True)
connection = sqlite3.connect(Path(__file__).parent / "database.db")
cursor = connection.cursor()
cursor.execute("PRAGMA foreign_keys = ON")

def create_access_levels_table():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS access (
    access_id INTEGER PRIMARY KEY,
    access_name TEXT
    )""")

def create_users_table():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    username TEXT NOT NULL UNIQUE COLLATE NOCASE,
    password_hash TEXT NOT NULL,
    access_id INTEGER NOT NULL REFERENCES access(access_id)
    )""")
    