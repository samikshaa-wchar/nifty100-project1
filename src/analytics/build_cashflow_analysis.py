import sqlite3
import pandas as pd

from src.analytics.cashflow_kpis import (
    free_cash_flow,
    capex_intensity,
    fcf_conversion_rate,
    capital_allocation_pattern,
)

DB_PATH = r"C:\Users\samik\OneDrive\Desktop\nifty100-project1\nifty100.db"


def fetch_data():
    conn = sqlite3.connect(DB_PATH)

    cashflow = pd.read_sql_query("SELECT * FROM cashflow", conn)
    pl = pd.read_sql_query("SELECT * FROM profitandloss", conn)

    conn.close()


    return cashflow, pl
    query = """
SELECT
    c.[Bluestock Fintech — Nifty 100  |  Cash Flow  |  1,187 records] AS company_id,
    c.[Unnamed: 1] AS year,
    c.[Unnamed: 2] AS operating_activity,
    c.[Unnamed: 3] AS investing_activity,
    c.[Unnamed: 4] AS financing_activity,
    p.[Unnamed: 1] AS sales,
    p.[Unnamed: 2] AS operating_profit,
    p.[Unnamed: 3] AS net_profit
FROM cashflow c
JOIN profitandloss p
  ON c.[Unnamed: 1] = p.[Unnamed: 1]
"""



def build():

    cashflow, pl = fetch_data()

    df = cashflow.merge(
    pl,
    on=["company_id", "year"],
    how="inner"
    )

    
    results = []

    for _, row in df.iterrows():
        fcf = free_cash_flow(
            row["operating_activity"],
            row["investing_activity"]
        )

        capex = capex_intensity(
            row["investing_activity"],
            row["sales"]
        )

        conversion = fcf_conversion_rate(
            fcf,
            row["operating_profit"]
        )

        pattern = capital_allocation_pattern(
            row["operating_activity"],
            row["investing_activity"],
            row["financing_activity"]
        )

        results.append({
            "company_id": row["company_id"],
            "year": row["year"],
            "free_cash_flow": fcf,
            "capex_intensity": capex,
            "fcf_conversion": conversion,
            "capital_pattern": pattern
        })

    conn = sqlite3.connect(DB_PATH)

    pd.DataFrame(results).to_sql(
        "cashflow_analysis",
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()

    print("Cashflow analysis created successfully!")
    print("Rows:", len(results))


if __name__ == "__main__":
    build()