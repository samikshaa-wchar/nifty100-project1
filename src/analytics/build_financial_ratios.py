import sqlite3
import pandas as pd

from src.analytics.ratios import (
    net_profit_margin,
    operating_profit_margin,
    return_on_equity,
    return_on_capital_employed,
    return_on_assets,
    debt_to_equity,
    asset_turnover
)

from src.analytics.cagr import revenue_cagr, pat_cagr, eps_cagr


DB_PATH = "db/nifty100.db"


def fetch_data():
    conn = sqlite3.connect(DB_PATH)

    query = """
    SELECT
        p.company_id,
        p.year,
        p.net_profit,
        p.sales,
        p.operating_profit,
        (p.operating_profit + p.other_income - p.interest) AS ebit,
        b.equity_capital,
        b.reserves,
        b.borrowings,
        b.total_assets
    FROM profitandloss p
    INNER JOIN balancesheet b
        ON p.company_id = b.company_id
        AND p.year = b.year
    """

    df = pd.read_sql_query(query, conn)

    conn.close()
    return df


def compute_ratios(row):

    roe = return_on_equity(
        row["net_profit"],
        row["equity_capital"],
        row["reserves"]
    )

    roce = return_on_capital_employed(
        row["ebit"],
        row["equity_capital"],
        row["reserves"],
        row["borrowings"]
    )

    roa = return_on_assets(
        row["net_profit"],
        row["total_assets"]
    )

    de = debt_to_equity(
        row["borrowings"],
        row["equity_capital"],
        row["reserves"]
    )

    return {
        "company_id": row["company_id"],
        "year": row["year"],
        "net_profit_margin_pct": net_profit_margin(row["net_profit"], row["sales"]),
        "operating_profit_margin_pct": operating_profit_margin(row["operating_profit"], row["sales"]),
        "roe_pct": roe,
        "roce_pct": roce,
        "roa_pct": roa,
        "debt_to_equity": de,
        "asset_turnover": asset_turnover(row["sales"], row["total_assets"]),
    }


def build():

    df = fetch_data()
    results = []

    for _, row in df.iterrows():
        try:
            res = compute_ratios(row)
            results.append(res)
        except Exception as e:
            print("Error in row:", row["company_id"], e)

    conn = sqlite3.connect(DB_PATH)

    pd.DataFrame(results).to_sql(
        "financial_ratios",
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()

    print("Financial ratios table created!")
    print("Total rows:", len(results))


if __name__ == "__main__":
    build()