import _sqlite3

connection = _sqlite3.connect("database.db")
cursor = connection.cursor()

def create_users_table():
    cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT NOT NULL UNIQUE COLLATE NOCASE, password_hash TEXT NOT NULL)")
