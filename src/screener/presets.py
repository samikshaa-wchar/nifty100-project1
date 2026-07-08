import pandas as pd


def quality_compounder(df):
    """
    Quality Compounder Preset
    ROE > 15%
    D/E < 1
    FCF > 0
    Revenue CAGR > 10%
    """

    result = df[
        (df["return_on_equity_pct"] > 15) &
        (df["debt_to_equity"] < 1.0) &
        (df["free_cash_flow_cr"] > 0) &
        (df["compounded_sales_growth"] > 10)
    ]

    return result
def value_pick(df):
    """
    Value Pick Preset
    P/E < 20
    P/B < 3
    D/E < 2
    Dividend Yield > 1%
    """

    result = df[
        (df["pe_ratio"] < 20) &
        (df["pb_ratio"] < 3) &
        (df["debt_to_equity"] < 2.0) &
        (df["dividend_yield_pct"] > 1)
    ]

    return result
def growth_accelerator(df):

    result = df[
        (df["compounded_profit_growth"] > 10) &
        (df["compounded_sales_growth"] > 10) &
        (df["debt_to_equity"] < 2.0)
    ]

    return result
def dividend_champion(df):
    """
    Dividend Champion Preset
    Dividend Yield > 2%
    Dividend Payout < 80%
    Free Cash Flow > 0
    """

    result = df[
        (df["dividend_yield_pct"] > 2) &
        (df["dividend_payout"] < 80) &
        (df["free_cash_flow_cr"] > 0)
    ]

    return result
def debt_free_blue_chip(df):
    """
    Debt-Free Blue Chip Preset
    D/E = 0
    ROE > 12%
    Revenue (Sales) > 5000
    """

    result = df[
        (df["debt_to_equity"] == 0) &
        (df["return_on_equity_pct"] > 12) &
        (df["sales"] > 5000)
    ]

    return result
def turnaround_watch(df):
    """
    Turnaround Watch Preset
    Revenue Growth > 10%
    Free Cash Flow > 0
    Debt to Equity < 2
    """

    result = df[
        (df["compounded_sales_growth"] > 10) &
        (df["free_cash_flow_cr"] > 0) &
        (df["debt_to_equity"] < 2)
    ]

    return result