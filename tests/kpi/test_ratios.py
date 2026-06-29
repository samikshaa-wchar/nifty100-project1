from src.analytics.ratios import (
    net_profit_margin,
    operating_profit_margin,
    return_on_equity,
    return_on_capital_employed,
    return_on_assets,
    debt_to_equity,
    high_leverage_flag,
    interest_coverage_ratio,
    icr_label,
    icr_warning,
    net_debt,
    asset_turnover,
)


def test_net_profit_margin():
    assert net_profit_margin(500, 1000) == 50.0


def test_net_profit_margin_zero_sales():
    assert net_profit_margin(500, 0) is None


def test_operating_profit_margin():
    assert operating_profit_margin(250, 1000) == 25.0


def test_return_on_equity():
    assert return_on_equity(500, 1000, 500) == 33.33


def test_return_on_capital_employed():
    assert return_on_capital_employed(600, 1000, 500, 500) == 30.0


def test_return_on_assets():
    assert return_on_assets(500, 5000) == 10.0


def test_debt_to_equity():
    assert debt_to_equity(500, 1000, 500) == 0.33


def test_debt_free():
    assert debt_to_equity(0, 1000, 500) == 0


def test_high_leverage_flag():
    assert high_leverage_flag(6.2, "Technology") is True


def test_financial_sector_no_flag():
    assert high_leverage_flag(6.2, "Financials") is False


def test_interest_coverage_ratio():
    assert interest_coverage_ratio(1000, 100, 200) == 5.5


def test_interest_zero():
    assert interest_coverage_ratio(1000, 100, 0) is None


def test_icr_label():
    assert icr_label(0) == "Debt Free"


def test_icr_warning():
    assert icr_warning(1.2) is True


def test_net_debt():
    assert net_debt(800, 250) == 550


def test_asset_turnover():
    assert asset_turnover(5000, 2500) == 2.0