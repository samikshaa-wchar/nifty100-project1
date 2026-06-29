"""
Sprint 2 - Day 09
Financial Ratio Engine
"""

# ==========================================================
# PROFITABILITY RATIOS
# ==========================================================

def net_profit_margin(net_profit, sales):
    if sales == 0:
        return None
    return round((net_profit / sales) * 100, 2)


def operating_profit_margin(operating_profit, sales):
    if sales == 0:
        return None
    return round((operating_profit / sales) * 100, 2)


def return_on_equity(net_profit, equity_capital, reserves):
    total_equity = equity_capital + reserves

    if total_equity <= 0:
        return None

    return round((net_profit / total_equity) * 100, 2)


def return_on_capital_employed(ebit, equity_capital, reserves, borrowings):
    total_capital = equity_capital + reserves + borrowings

    if total_capital <= 0:
        return None

    return round((ebit / total_capital) * 100, 2)


def return_on_assets(net_profit, total_assets):
    if total_assets == 0:
        return None

    return round((net_profit / total_assets) * 100, 2)


# ==========================================================
# LEVERAGE RATIOS
# ==========================================================

def debt_to_equity(borrowings, equity_capital, reserves):
    """
    Debt to Equity Ratio
    """

    if borrowings == 0:
        return 0

    total_equity = equity_capital + reserves

    if total_equity <= 0:
        return None

    return round(borrowings / total_equity, 2)


def high_leverage_flag(de_ratio, broad_sector):
    """
    True if D/E > 5 and company is NOT Financials
    """

    if de_ratio is None:
        return False

    if broad_sector.lower() == "financials":
        return False

    return de_ratio > 5


def interest_coverage_ratio(operating_profit, other_income, interest):
    """
    Interest Coverage Ratio
    """

    if interest == 0:
        return None

    return round((operating_profit + other_income) / interest, 2)


def icr_label(interest):
    """
    Debt Free label
    """

    if interest == 0:
        return "Debt Free"

    return ""


def icr_warning(icr):
    """
    Warning if ICR < 1.5
    """

    if icr is None:
        return False

    return icr < 1.5


def net_debt(borrowings, investments):
    """
    Net Debt
    """

    return borrowings - investments


def asset_turnover(sales, total_assets):
    """
    Asset Turnover
    """

    if total_assets == 0:
        return None

    return round(sales / total_assets, 2)


# ==========================================================
# TESTING
# ==========================================================

if __name__ == "__main__":

    print("========== DAY 8 ==========")

    print("Net Profit Margin")
    print(net_profit_margin(500, 1000))
    print(net_profit_margin(500, 0))

    print("\nOperating Profit Margin")
    print(operating_profit_margin(250, 1000))
    print(operating_profit_margin(250, 0))

    print("\nReturn on Equity")
    print(return_on_equity(500, 1000, 500))
    print(return_on_equity(500, -1000, 500))

    print("\nReturn on Capital Employed")
    print(return_on_capital_employed(600, 1000, 500, 500))
    print(return_on_capital_employed(600, -1000, 500, 0))

    print("\nReturn on Assets")
    print(return_on_assets(500, 5000))
    print(return_on_assets(500, 0))

    print("\n========== DAY 9 ==========")

    print("\nDebt to Equity")
    print(debt_to_equity(500, 1000, 500))
    print(debt_to_equity(0, 1000, 500))
    print(debt_to_equity(500, -1000, 500))

    print("\nHigh Leverage Flag")
    print(high_leverage_flag(6.2, "Technology"))
    print(high_leverage_flag(6.2, "Financials"))

    print("\nInterest Coverage Ratio")
    print(interest_coverage_ratio(1000, 100, 200))
    print(interest_coverage_ratio(1000, 100, 0))

    print("\nICR Label")
    print(icr_label(0))
    print(icr_label(200))

    print("\nICR Warning")
    print(icr_warning(1.2))
    print(icr_warning(3.5))

    print("\nNet Debt")
    print(net_debt(800, 250))

    print("\nAsset Turnover")
    print(asset_turnover(5000, 2500))
    print(asset_turnover(5000, 0))