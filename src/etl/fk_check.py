import sqlite3

conn = sqlite3.connect("nifty100.db")

cursor = conn.cursor()

cursor.execute("PRAGMA foreign_key_check")

errors = cursor.fetchall()

print("FK Errors:", len(errors))

conn.close()