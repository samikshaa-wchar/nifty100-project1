import sqlite3

conn = sqlite3.connect("db/nifty100.db")
cursor = conn.cursor()

print(cursor.execute("PRAGMA table_info(cashflow)").fetchall())

conn.close()
py -3.11 final_check.pypy -3.11 final_check.py