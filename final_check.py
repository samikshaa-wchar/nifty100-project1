import sqlite3

DB = "nifty100.db"

conn = sqlite3.connect(DB)
cur = conn.cursor()

print("\n===== SPRINT 2 FINAL CHECK =====\n")

# 1. Cashflow rows check
cur.execute("SELECT COUNT(*) FROM cashflow_analysis")
cashflow_rows = cur.fetchone()[0]
print("Cashflow rows:", cashflow_rows)

# 2. Financial ratios rows check
try:
    cur.execute("SELECT COUNT(*) FROM financial_ratios")
    ratio_rows = cur.fetchone()[0]
except:
    ratio_rows = 0

print("Financial ratios rows:", ratio_rows)


# 4. KPI column check
try:
    cur.execute("PRAGMA table_info(financial_ratios)")
    cols = cur.fetchall()
    print("\nKPI Columns count:", len(cols))
except:
    print("\nfinancial_ratios table not found")

# 5. Final status
print("\n===== STATUS =====")

if cashflow_rows > 0:
    print("✔ Cashflow OK")
else:
    print("❌ Cashflow Missing")

if ratio_rows >= 1100:
    print("✔ Financial Ratios OK")
else:
    print("❌ Financial Ratios Missing / Incomplete")

print("\n===== DONE =====")

conn.close()