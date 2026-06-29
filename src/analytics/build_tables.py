import sqlite3
import pandas as pd

DB = "nifty100.db"

def clean_cashflow():
    df = pd.read_excel("data/raw/cashflow.xlsx")

    # First data row contains real column names
    df.columns = df.iloc[0]
    df = df[1:].reset_index(drop=True)

    conn = sqlite3.connect(DB)
    df.to_sql("cashflow", conn, if_exists="replace", index=False)
    conn.close()

    print("cashflow loaded ✔")


def clean_profitandloss():
    df = pd.read_excel("data/raw/profitandloss.xlsx")

    # First data row contains real column names
    df.columns = df.iloc[0]
    df = df[1:].reset_index(drop=True)

    conn = sqlite3.connect(DB)
    df.to_sql("profitandloss", conn, if_exists="replace", index=False)
    conn.close()

    print("profitandloss loaded ✔")


if __name__ == "__main__":
    clean_cashflow()
    clean_profitandloss()