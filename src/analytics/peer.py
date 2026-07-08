import sqlite3
import pandas as pd
import os

os.makedirs("reports/radar_charts", exist_ok=True)
peer_groups = pd.read_excel("data/raw/peer_groups.xlsx")
print(peer_groups.head())
print(peer_groups.columns)

# Peer Groups
peer_groups = pd.read_excel("data/raw/peer_groups.xlsx")

# SQLite Database
conn = sqlite3.connect(r"C:\Users\samik\OneDrive\Desktop\nifty100-project1\db\nifty100.db")   # <-- apna database name check kar lena

financial_ratios = pd.read_sql(
    "SELECT * FROM financial_ratios",
    conn
)

print(financial_ratios.head())
print(financial_ratios.columns)
# Merge financial ratios with peer groups

peer_data = financial_ratios.merge(
    peer_groups,
    on="company_id",
    how="left"
)

print(peer_data.head())
print(peer_data.shape)
print(peer_data.columns.tolist())

conn = sqlite3.connect("data/nifty100.db")   # Agar DB ka path alag hai to badal dena

tables = pd.read_sql(
    "SELECT name FROM sqlite_master WHERE type='table';",
    conn
)

print(tables)

conn = sqlite3.connect(
    r"C:\Users\samik\OneDrive\Desktop\nifty100-project1\db\nifty100.db"
)

tables = pd.read_sql("""
SELECT name
FROM sqlite_master
WHERE type='table';
""", conn)

print("\n===== DATABASE TABLES =====")
print(tables)

# CAGR Analysis
cagr = pd.read_sql(
    "SELECT * FROM cagr_analysis LIMIT 5",
    conn
)

print("\n===== CAGR ANALYSIS =====")
print(cagr.head())
print(cagr.columns.tolist())


# Cashflow Analysis
cashflow = pd.read_sql(
    "SELECT * FROM cashflow_analysis LIMIT 5",
    conn
)

print("\n===== CASHFLOW ANALYSIS =====")
print(cashflow.head())
print(cashflow.columns.tolist())
tables_to_check = [
    "analysis",
    "profitandloss",
    "balancesheet",
    "cashflow",
    "financial_ratios",
    "cashflow_analysis",
    "cagr_analysis"
]

for table in tables_to_check:

    df = pd.read_sql(
        f"SELECT * FROM {table} LIMIT 1",
        conn
    )

    print(f"\n===== {table} =====")
    print(df.columns.tolist())

    # Latest financial ratios per company

latest_ratios = pd.read_sql("""

SELECT f.*

FROM financial_ratios f

INNER JOIN (

    SELECT company_id,
           MAX(year) AS latest_year

    FROM financial_ratios

    GROUP BY company_id

) latest

ON f.company_id = latest.company_id

AND f.year = latest.latest_year

""", conn)

print("\n===== LATEST FINANCIAL RATIOS =====")
print(latest_ratios.head())
print(latest_ratios.shape)
# Merge latest ratios + CAGR + Cashflow + Peer Groups
latest_cashflow = pd.read_sql("""

SELECT c.*

FROM cashflow_analysis c

INNER JOIN (

    SELECT company_id,
           MAX(year) AS latest_year

    FROM cashflow_analysis

    GROUP BY company_id

) latest

ON c.company_id = latest.company_id

AND c.year = latest.latest_year

""", conn)

print("\n===== LATEST CASHFLOW =====")
print(latest_cashflow.head())
print(latest_cashflow.shape)
peer_data = (
    latest_ratios
    .merge(
        cagr[[
            "company_id",
            "revenue_cagr",
            "pat_cagr",
            "eps_cagr"
        ]],
        on="company_id",
        how="left"
    )
    .merge(
        latest_cashflow[[
            "company_id",
            "free_cash_flow"
        ]],
        on="company_id",
        how="left"
    )
    .merge(
        peer_groups[[
            "company_id",
            "peer_group_name",
            "is_benchmark"
        ]],
        on="company_id",
        how="left"
    )
)

print("\n===== MERGED DATA =====")
print(peer_data.head())
print(peer_data.shape)
metrics = [
    "roe_pct",
    "roce_pct",
    "net_profit_margin_pct",
    "debt_to_equity",
    "free_cash_flow",
    "revenue_cagr",
    "pat_cagr",
    "eps_cagr",
    "asset_turnover"
]

results = []

for group_name, group in peer_data.groupby("peer_group_name"):

    if pd.isna(group_name):
        continue

    temp = group.copy()

    for metric in metrics:

        if metric == "debt_to_equity":
            temp[f"{metric}_percentile"] = (
                1 - temp[metric].rank(pct=True)
            )
        else:
            temp[f"{metric}_percentile"] = (
                temp[metric].rank(pct=True)
            )

    results.append(temp)

peer_percentiles = pd.concat(results, ignore_index=True)

print(peer_percentiles.head())
print(peer_percentiles.shape)
peer_percentiles.to_sql(
    "peer_percentiles",
    conn,
    if_exists="replace",
    index=False
)

print("\npeer_percentiles table created successfully.")
check = pd.read_sql(
    "SELECT * FROM peer_percentiles LIMIT 10",
    conn
)

print(check)
print("\n===== PEER GROUP COUNT =====")
print(peer_data["peer_group_name"].value_counts(dropna=False))

latest_cashflow = pd.read_sql("""

SELECT c.*

FROM cashflow_analysis c

INNER JOIN (

    SELECT company_id,
           MAX(year) AS latest_year

    FROM cashflow_analysis

    GROUP BY company_id

) latest

ON c.company_id = latest.company_id

AND c.year = latest.latest_year

""", conn)

print(latest_cashflow.shape)
latest_cashflow = (
    latest_cashflow
    .sort_values("year")
    .drop_duplicates(subset="company_id", keep="last")
)

print("\n===== LATEST CASHFLOW AFTER REMOVE DUPLICATES =====")
print(latest_cashflow.shape)
abb = pd.read_sql("""
SELECT *
FROM cashflow_analysis
WHERE company_id='ABB'
ORDER BY year;
""", conn)

print(abb)
latest_cashflow = latest_cashflow.drop_duplicates(
    subset=["company_id"],
    keep="last"
)

print(latest_cashflow.shape)
print(peer_data.columns.tolist())
conn.close()
