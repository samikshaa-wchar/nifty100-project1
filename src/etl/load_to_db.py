import sqlite3

conn = sqlite3.connect("db/nifty100.db")
cursor = conn.cursor()

print("Companies rows:")
print(cursor.execute("SELECT COUNT(*) FROM companies").fetchone())

conn.close()