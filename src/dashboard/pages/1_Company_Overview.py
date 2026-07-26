import streamlit as st
from src.dashboard.db import get_companies

st.set_page_config(
    page_title="Company Overview",
    layout="wide"
)

st.title("🏢 Company Overview")

companies = get_companies()

st.subheader("Nifty 100 Companies")

st.dataframe(
    companies,
    use_container_width=True
)

st.metric(
    "Total Companies",
    len(companies)
)