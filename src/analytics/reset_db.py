import sqlite3

conn = sqlite3.connect("nifty100.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS cashflow")
cur.execute("DROP TABLE IF EXISTS cashflow_analysis")

conn.commit()
conn.close()

print("✅ Database cleaned successfully")