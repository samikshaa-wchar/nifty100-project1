import streamlit as st
from src.dashboard.db import run_query

st.set_page_config(
    page_title="Valuation",
    layout="wide"
)

st.title("💰 Stock Valuation Dashboard")

query = """
SELECT 
    ticker,
    pe_ratio,
    pb_ratio
FROM financial_ratios
LIMIT 100
"""

df = run_query(query)

st.subheader("Valuation Metrics")

st.dataframe(
    df,
    use_container_width=True
)


# Valuation Status

if not df.empty:

    avg_pe = df["pe_ratio"].mean()
    avg_pb = df["pb_ratio"].mean()

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Average PE Ratio",
            round(avg_pe,2)
        )

    with col2:
        st.metric(
            "Average PB Ratio",
            round(avg_pb,2)
        )


st.info(
    "Lower PE/PB compared with peers may indicate undervaluation."
)