import sqlite3
import pandas as pd
import streamlit as st

DB_PATH = "nifty100.db"


@st.cache_data(ttl=600)
def run_query(query, params=()):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(query, conn, params=params)
    conn.close()
    return df


@st.cache_data(ttl=600)
def get_companies():
    return run_query("SELECT * FROM companies")


@st.cache_data(ttl=600)
def get_ratios(ticker=None):
    if ticker:
        return run_query(
            "SELECT * FROM financial_ratios WHERE ticker=?",
            (ticker,)
        )

    return run_query(
        "SELECT * FROM financial_ratios"
    )


@st.cache_data(ttl=600)
def get_cashflow():
    return run_query(
        "SELECT * FROM cashflow_analysis"
    )


@st.cache_data(ttl=600)
def get_cagr():
    return run_query(
        "SELECT * FROM cagr_analysis"
    )