import sqlite3
import pandas as pd

from src.analytics.cagr import (
    revenue_cagr,
    pat_cagr,
    eps_cagr
)

DB_PATH = "db/nifty100.db"


def fetch_data():
    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query("""
        SELECT
            company_id,
            year,
            sales,
            net_profit,
            eps
        FROM profitandloss
        ORDER BY company_id, year
    """, conn)

    conn.close()
    return df


def build():

    df = fetch_data()

    results = []

    for company in df["company_id"].unique():

        temp = df[df["company_id"] == company].sort_values("year")

        if len(temp) < 3:
            continue

        start = temp.iloc[0]
        end = temp.iloc[-1]

        years = len(temp) - 1

        rev, rev_status = revenue_cagr(
            start["sales"],
            end["sales"],
            years
        )

        pat, pat_status = pat_cagr(
            start["net_profit"],
            end["net_profit"],
            years
        )

        eps, eps_status = eps_cagr(
            start["eps"],
            end["eps"],
            years
        )

        results.append({
            "company_id": company,
            "start_year": start["year"],
            "end_year": end["year"],
            "revenue_cagr": rev,
            "pat_cagr": pat,
            "eps_cagr": eps,
            "revenue_status": rev_status,
            "pat_status": pat_status,
            "eps_status": eps_status
        })

    conn = sqlite3.connect(DB_PATH)

    pd.DataFrame(results).to_sql(
        "cagr_analysis",
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()

    print("CAGR table created successfully")
    print("Rows:", len(results))


if __name__ == "__main__":
    build()