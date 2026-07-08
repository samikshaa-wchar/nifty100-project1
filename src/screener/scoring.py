import pandas as pd


def normalize_score(series):
    """
    Normalize values between 0 and 100
    """

    minimum = series.min()
    maximum = series.max()

    if minimum == maximum:
        return pd.Series(50, index=series.index)

    score = ((series - minimum) / (maximum - minimum)) * 100

    return score


def calculate_composite_score(df):

    result = df.copy()

    # Profitability
    result["roe_score"] = normalize_score(result["return_on_equity_pct"])
    result["npm_score"] = normalize_score(result["net_profit_margin_pct"])

    # Cash Flow
    result["fcf_score"] = normalize_score(result["free_cash_flow_cr"])

    # Growth
    result["sales_growth_score"] = normalize_score(
        result["compounded_sales_growth"]
    )

    result["profit_growth_score"] = normalize_score(
        result["compounded_profit_growth"]
    )

    # Leverage (Lower D/E is Better)
    result["de_score"] = 100 - normalize_score(result["debt_to_equity"])

    # Composite Score
    result["composite_quality_score"] = (
        result["roe_score"] * 0.25 +
        result["npm_score"] * 0.15 +
        result["fcf_score"] * 0.20 +
        result["sales_growth_score"] * 0.15 +
        result["profit_growth_score"] * 0.15 +
        result["de_score"] * 0.10
    )

    result["composite_quality_score"] = result[
        "composite_quality_score"
    ].round(2)

    return result