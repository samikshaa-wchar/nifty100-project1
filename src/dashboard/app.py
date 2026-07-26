import streamlit as st
from db import run_query

st.set_page_config(
    page_title="Nifty 100 Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Nifty 100 Analytics Dashboard")

st.sidebar.title("Navigation")
st.sidebar.info(
    "Use pages from sidebar for detailed analysis"
)


# Company Count
companies = run_query(
    "SELECT * FROM companies"
)

# Ratios
ratios = run_query(
    "SELECT * FROM financial_ratios"
)


col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Companies",
        len(companies)
    )

with col2:
    st.metric(
        "Financial Records",
        len(ratios)
    )

with col3:
    st.metric(
        "Dashboard Status",
        "Active ✅"
    )


st.divider()

st.subheader("Financial Ratio Preview")

st.dataframe(
    ratios.head(20),
    use_container_width=True
)
import matplotlib.pyplot as plt


st.divider()

st.subheader("📈 PE Ratio Distribution")

if "pe_ratio" in ratios.columns:

    fig, ax = plt.subplots()

    ax.hist(
        ratios["pe_ratio"].dropna(),
        bins=20
    )

    ax.set_xlabel("PE Ratio")
    ax.set_ylabel("Number of Companies")

    st.pyplot(fig)


st.subheader("🏭 Sector Distribution")

if "sector" in companies.columns:

    sector_count = (
        companies["sector"]
        .value_counts()
    )

    st.bar_chart(
        sector_count
    )