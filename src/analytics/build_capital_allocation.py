import sqlite3
import pandas as pd

from src.analytics.cashflow_kpis import capital_allocation_pattern

DB = "nifty100.db"

conn = sqlite3.connect(DB)

df = pd.read_sql_query("""
SELECT
    company_id,
    year,
    operating_activity,
    investing_activity,
    financing_activity
FROM cashflow
""", conn)

results = []

for _, row in df.iterrows():

    pattern = capital_allocation_pattern(
        row["operating_activity"],
        row["investing_activity"],
        row["financing_activity"]
    )

    results.append({
        "company_id": row["company_id"],
        "year": row["year"],
        "cfo_sign": "+" if float(str(row["operating_activity"]).replace(",", "").replace("(", "-").replace(")", "")) > 0 else "-",
        "cfi_sign": "+" if float(str(row["investing_activity"]).replace(",", "").replace("(", "-").replace(")", "")) > 0 else "-",
        "cff_sign": "+" if float(str(row["financing_activity"]).replace(",", "").replace("(", "-").replace(")", "")) > 0 else "-",
        "pattern_label": pattern
    })

out = pd.DataFrame(results)

out.to_sql(
    "capital_allocation",
    conn,
    if_exists="replace",
    index=False
)

out.to_csv(
    "output/capital_allocation.csv",
    index=False
)

conn.close()

print("Capital Allocation table created successfully!")
print("Rows:", len(out))