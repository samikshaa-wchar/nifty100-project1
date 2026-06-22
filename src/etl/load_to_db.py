import pandas as pd
import sqlite3
import os

conn = sqlite3.connect("nifty100.db")

files = {
    "companies.xlsx": "companies",
    "profitandloss.xlsx": "profitandloss",
    "balancesheet.xlsx": "balancesheet",
    "cashflow.xlsx": "cashflow",
    "analysis.xlsx": "analysis",
    "documents.xlsx": "documents",
    "prosandcons.xlsx": "prosandcons",
    "sectors.xlsx": "sectors",
    "stock_prices.xlsx": "stock_prices",
    "financial_ratios.xlsx": "financial_ratios"
}

for file, table in files.items():

    path = os.path.join("data/raw", file)

    df = pd.read_excel(path)

    df.to_sql(
        table,
        conn,
        if_exists="replace",
        index=False
    )

    print(f"Loaded {file} -> {table}")

conn.close()

print("All files loaded successfully")