import sqlite3
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# -------------------------
# Database Connection
# -------------------------

conn = sqlite3.connect(
    r"C:\Users\samik\OneDrive\Desktop\nifty100-project1\db\nifty100.db"
)

# -------------------------
# Load Data
# -------------------------

peer_data = pd.read_sql(
    "SELECT * FROM peer_percentiles",
    conn
)

print("\n===== PEER DATA =====")
print(peer_data.head())
print(peer_data.shape)

# -------------------------
# Output Folder
# -------------------------

os.makedirs("reports/radar_charts", exist_ok=True)

metrics = [
    "roe_pct_percentile",
    "roce_pct_percentile",
    "net_profit_margin_pct_percentile",
    "debt_to_equity_percentile",
    "free_cash_flow_percentile",
    "revenue_cagr_percentile",
    "pat_cagr_percentile",
    "asset_turnover_percentile"
]
# -------------------------
# Radar Chart Function
# -------------------------

def create_radar_chart(company_name, values):

    # Agar kisi metric me NaN hai to 0 kar do
    values = [0 if pd.isna(v) else float(v) for v in values]

    # Radar close karne ke liye first value repeat
    values = values + values[:1]

    angles = np.linspace(
        0,
        2 * np.pi,
        len(metrics),
        endpoint=False
    ).tolist()

    angles += angles[:1]

    fig, ax = plt.subplots(
        figsize=(6, 6),
        subplot_kw=dict(polar=True)
    )

    ax.plot(
        angles,
        values,
        linewidth=2
    )

    ax.fill(
        angles,
        values,
        alpha=0.25
    )

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(
        [
            "ROE",
            "ROCE",
            "NPM",
            "D/E",
            "FCF",
            "Revenue CAGR",
            "PAT CAGR",
            "Asset Turnover"
        ],
        fontsize=9
    )

    ax.set_ylim(0, 1)

    plt.title(company_name)

    plt.savefig(
        f"reports/radar_charts/{company_name}_radar.png",
        dpi=200,
        bbox_inches="tight"
    )

    plt.close()
    # -------------------------
# Generate Radar Charts
# -------------------------

count = 0

for _, row in peer_data.iterrows():

    company = row["company_id"]

    values = []

    for metric in metrics:
        value = row.get(metric, 0)

        if pd.isna(value):
            value = 0

        values.append(value)

    create_radar_chart(company, values)
    count += 1

print(f"\n✅ {count} radar charts generated successfully.")