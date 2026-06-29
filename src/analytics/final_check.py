import sqlite3
import os

# 🔥 IMPORTANT: absolute DB path (fixes your error)
DB = r"C:\Users\samik\OneDrive\Desktop\nifty100-project1\nifty100.db"





print("\n===== SPRINT 2 FINAL CHECK =====\n")

# check if DB exists
if not os.path.exists(DB):
    print("❌ Database file not found at:", DB)
    exit()

conn = sqlite3.connect(DB)
cur = conn.cursor()

# 1. Cashflow table check
try:
    cur.execute("SELECT COUNT(*) FROM cashflow_analysis")
    cashflow_rows = cur.fetchone()[0]
    print("Cashflow rows:", cashflow_rows)
except Exception as e:
    print("❌ cashflow_analysis missing:", e)
    cashflow_rows = 0

# 2. Financial ratios
try:
    cur.execute("SELECT COUNT(*) FROM financial_ratios")
    ratio_rows = cur.fetchone()[0]
    print("Financial ratios rows:", ratio_rows)
except Exception as e:
    print("❌ financial_ratios missing:", e)
    ratio_rows = 0

# 3. Capital allocation
try:
    cur.execute("SELECT COUNT(*) FROM capital_allocation")
    cap_rows = cur.fetchone()[0]
    print("Capital allocation rows:", cap_rows)
except Exception as e:
    print("❌ capital_allocation missing:", e)
    cap_rows = 0

# 4. KPI columns check
try:
    cur.execute("PRAGMA table_info(financial_ratios)")
    cols = cur.fetchall()
    print("\nKPI Columns:", len(cols))
except:
    print("\n❌ financial_ratios table not found")

# 5. FINAL STATUS
print("\n===== STATUS =====")

if cashflow_rows > 0:
    print("✔ Cashflow OK")
else:
    print("❌ Cashflow Missing")

if ratio_rows >= 1100:
    print("✔ Financial Ratios OK")
else:
    print("❌ Financial Ratios Missing / Incomplete")

if cap_rows > 0:
    print("✔ Capital Allocation OK")
else:
    print("❌ Capital Allocation Missing")

print("\n===== DONE =====")

conn.close()