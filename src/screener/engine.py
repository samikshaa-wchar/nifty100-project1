import pandas as pd
import yaml
from pathlib import Path
from presets import quality_compounder, value_pick
from presets import quality_compounder
from presets import (
    quality_compounder,
    value_pick,
    growth_accelerator,
    dividend_champion,
    debt_free_blue_chip,
    turnaround_watch
)
from scoring import calculate_composite_score
from export import export_to_excel
# ==============================
# Load YAML Config
# ==============================
def load_config():
    config_path = Path("config") / "screener_config.yaml"

    with open(config_path, "r") as file:
        config = yaml.safe_load(file)

    return config


# ==============================
# Load All Required Excel Files
# ==============================
def load_all_data():

    # Financial Ratios
    financial = pd.read_excel(
        "data/raw/financial_ratios.xlsx"
    )

    # Analysis
    analysis = pd.read_excel(
        "data/raw/analysis.xlsx",
        header=1
    )

    # Market Cap
    market = pd.read_excel(
        "data/raw/market_cap.xlsx"
    )

    # Profit & Loss
    pnl = pd.read_excel(
        "data/raw/profitandloss.xlsx",
        header=1
    )

    # Remove extra spaces
    financial.columns = financial.columns.str.strip()
    analysis.columns = analysis.columns.str.strip()
    market.columns = market.columns.str.strip()
    pnl.columns = pnl.columns.str.strip()

    # Convert year to string
    financial["year"] = financial["year"].astype(str)
    market["year"] = market["year"].astype(str)
    pnl["year"] = pnl["year"].astype(str)

    # Extract only year number
    financial["year"] = financial["year"].str.extract(r"(\d{4})")
    market["year"] = market["year"].str.extract(r"(\d{4})")
    pnl["year"] = pnl["year"].str.extract(r"(\d{4})")

    # Extract 5 Years Sales CAGR
    analysis["compounded_sales_growth"] = (
    analysis["compounded_sales_growth"]
    .astype(str)
    .str.extract(r"5\s*Years:\s*([0-9.]+)")
)

    analysis["compounded_sales_growth"] = pd.to_numeric(
    analysis["compounded_sales_growth"],
    errors="coerce"
)

# Extract 5 Years Profit CAGR
    analysis["compounded_profit_growth"] = (
    analysis["compounded_profit_growth"]
    .astype(str)
    .str.extract(r"5\s*Years:\s*([0-9.]+)")
)

    analysis["compounded_profit_growth"] = pd.to_numeric(
    analysis["compounded_profit_growth"],
    errors="coerce"
)
    print(analysis["compounded_sales_growth"].head(10))
    print(analysis["compounded_profit_growth"].head(10))

    return financial, analysis, market, pnl

# ==============================
# Create Master DataFrame
# ==============================
def create_master_dataframe(financial, analysis, market, pnl):

    # Remove duplicate id columns
    analysis = analysis.drop(columns=["id"], errors="ignore")
    market = market.drop(columns=["id"], errors="ignore")
    pnl = pnl.drop(columns=["id"], errors="ignore")

    # Merge Financial + Analysis
    master_df = financial.merge(
        analysis,
        on="company_id",
        how="left"
    )

    # Merge Market Cap
    master_df = master_df.merge(
        market,
        on=["company_id", "year"],
        how="left"
    )

    # Merge Profit & Loss
    master_df = master_df.merge(
        pnl,
        on=["company_id", "year"],
        how="left",
        suffixes=("", "_pnl")
    )

    return master_df


# ==============================
# Apply Screener Filters
# ==============================
def apply_filters(df, config):

    filters = config["filters"]

    df = df[df["return_on_equity_pct"] >= filters["roe_min"]]
    df = df[df["debt_to_equity"] <= filters["de_max"]]
    df = df[df["free_cash_flow_cr"] >= filters["fcf_min"]]
    df = df[df["compounded_sales_growth"] >= filters["revenue_cagr_5yr_min"]]
    df = df[df["compounded_profit_growth"] >= filters["pat_cagr_5yr_min"]]
    df = df[df["operating_profit_margin_pct"] >= filters["opm_min"]]
    df = df[df["pe_ratio"] <= filters["pe_max"]]
    df = df[df["pb_ratio"] <= filters["pb_max"]]
    df = df[df["dividend_yield_pct"] >= filters["dividend_yield_min"]]
    df = df[df["interest_coverage"] >= filters["icr_min"]]
    df = df[df["market_cap_crore"] >= filters["market_cap_min"]]
    df = df[df["net_profit"] >= filters["net_profit_min"]]
    df = df[df["asset_turnover"] >= filters["asset_turnover_min"]]
    df = df[df["sales"] >= filters["sales_min"]]

    return df
# ==============================
# Main Program
# ==============================
if __name__ == "__main__":

    print("=" * 60)
    print("AI Screener Engine")
    print("=" * 60)

    # Load Config
    config = load_config()

    # Load Excel Files
    financial, analysis, market, pnl = load_all_data()

    # Create Master DataFrame
    master_df = create_master_dataframe(
        financial,
        analysis,
        market,
        pnl
    )
    # Calculate Composite Quality Score
    master_df = calculate_composite_score(master_df)
    # Sort by Composite Score (Highest First)
    master_df = master_df.sort_values(
    by="composite_quality_score",
    ascending=False
    )

    print("\nMaster DataFrame Created Successfully")
    print("Shape:", master_df.shape)

    # Apply Filters
    filtered_df = apply_filters(master_df, config)

    print("\nFiltered Data")
    print(filtered_df.head())

    print("\nFiltered Shape")
    print(filtered_df.shape)

    print("\nMaster DataFrame Columns")
    print(master_df.columns.tolist())

    print("\nDone!")

    # Run Quality Compounder Preset
    quality_df = quality_compounder(master_df)

    print("\n==============================")
    print("QUALITY COMPOUNDER PRESET")
    print("==============================")
    print("Companies Found:", len(quality_df))

    print(quality_df[
    [
        "company_id",
        "return_on_equity_pct",
        "debt_to_equity",
        "free_cash_flow_cr",
        "compounded_sales_growth",
    ]
    ].head(10))
    # Run Value Pick Preset
    value_df = value_pick(master_df)

    print("\n==============================")
    print("VALUE PICK PRESET")
    print("==============================")
    print("Companies Found:", len(value_df))

    print(value_df[
    [
        "company_id",
        "pe_ratio",
        "pb_ratio",
        "debt_to_equity",
        "dividend_yield_pct",
    ]
    ].head(10))
    # Run Growth Accelerator Preset
    growth_df = growth_accelerator(master_df)

    print("\n==============================")
    print("GROWTH ACCELERATOR PRESET")
    print("==============================")
    print("Companies Found:", len(growth_df))

    print(growth_df[
    [
        "company_id",
        "compounded_profit_growth",
        "compounded_sales_growth",
        "debt_to_equity",
    ]
    ].head(10))
    # Run Dividend Champion Preset
    dividend_df = dividend_champion(master_df)

    print("\n==============================")
    print("DIVIDEND CHAMPION PRESET")
    print("==============================")
    print("Companies Found:", len(dividend_df))

    print(dividend_df[
    [
        "company_id",
        "dividend_yield_pct",
        "dividend_payout",
        "free_cash_flow_cr"
    ]
    ].head(10))
    # Run Debt-Free Blue Chip Preset
    bluechip_df = debt_free_blue_chip(master_df)

    print("\n==============================")
    print("DEBT-FREE BLUE CHIP PRESET")
    print("==============================")
    print("Companies Found:", len(bluechip_df))

    print(bluechip_df[
    [
        "company_id",
        "debt_to_equity",
        "return_on_equity_pct",
        "sales"
    ]
    ].head(10))
    # Run Turnaround Watch Preset
    turnaround_df = turnaround_watch(master_df)

    print("\n==============================")
    print("TURNAROUND WATCH PRESET")
    print("==============================")
    print("Companies Found:", len(turnaround_df))

    print(turnaround_df[
    [
        "company_id",
        "compounded_sales_growth",
        "free_cash_flow_cr",
        "debt_to_equity"
    ]
    ].head(10))
    print("\n==============================")
    print("COMPOSITE QUALITY SCORE")
    print("==============================")

    print(
    master_df[
        [
            "company_id",
            "return_on_equity_pct",
            "net_profit_margin_pct",
            "free_cash_flow_cr",
            "compounded_sales_growth",
            "compounded_profit_growth",
            "debt_to_equity",
            "composite_quality_score",
        ]
    ].head(10)
    )
    print("\n==============================")
    print("TOP 10 HIGHEST QUALITY COMPANIES")
    print("==============================")

    print(
    master_df[
        [
            "company_id",
            "composite_quality_score"
        ]
    ].head(10)
    )
    # ==========================
    # Export All Presets
    # ==========================

    preset_data = {
    "Quality Compounder": quality_df,
    "Value Pick": value_df,
    "Growth Accelerator": growth_df,
    "Dividend Champion": dividend_df,
    "Debt Free Blue Chip": bluechip_df,
    "Turnaround Watch": turnaround_df
    }

    export_to_excel(preset_data)