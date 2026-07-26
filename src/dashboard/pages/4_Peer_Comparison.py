import streamlit as st
from src.dashboard.db import run_query

st.set_page_config(
    page_title="Peer Comparison",
    layout="wide"
)

st.title("👥 Peer Comparison Dashboard")


query = """
SELECT *
FROM peer_percentiles
LIMIT 100
"""


df = run_query(query)


st.subheader("Peer Group Analysis")

st.dataframe(
    df,
    use_container_width=True
)


if not df.empty:

    st.metric(
        "Total Peer Records",
        len(df)
    )