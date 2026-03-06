import sqlite3

def connect():
    return sqlite3.connect("bank.db", check_same_thread=False)

conn = connect()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
email TEXT,
pin TEXT,
balance INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions(
id INTEGER PRIMARY KEY AUTOINCREMENT,
email TEXT,
type TEXT,
amount INTEGER
)
""")

conn.commit()