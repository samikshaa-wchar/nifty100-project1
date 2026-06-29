"""
Sprint 2 - Day 10
CAGR Engine
"""

from math import pow


def calculate_cagr(start_value, end_value, years):
    """
    CAGR Formula:
    ((End / Start) ** (1 / Years) - 1) * 100
    """

    if years <= 0:
        return None, "INVALID_YEARS"

    if start_value == 0:
        return None, "ZERO_BASE"

    if years < 3:
        return None, "INSUFFICIENT"

    if start_value > 0 and end_value > 0:
        cagr = (pow(end_value / start_value, 1 / years) - 1) * 100
        return round(cagr, 2), "NORMAL"

    if start_value > 0 and end_value < 0:
        return None, "DECLINE_TO_LOSS"

    if start_value < 0 and end_value > 0:
        return None, "TURNAROUND"

    if start_value < 0 and end_value < 0:
        return None, "BOTH_NEGATIVE"

    return None, "UNKNOWN"


def revenue_cagr(start_revenue, end_revenue, years):
    return calculate_cagr(start_revenue, end_revenue, years)


def pat_cagr(start_pat, end_pat, years):
    return calculate_cagr(start_pat, end_pat, years)


def eps_cagr(start_eps, end_eps, years):
    return calculate_cagr(start_eps, end_eps, years)


if __name__ == "__main__":

    print("Revenue CAGR")
    print(revenue_cagr(100, 200, 5))

    print("\nPAT CAGR")
    print(pat_cagr(200, 400, 5))

    print("\nEPS CAGR")
    print(eps_cagr(20, 50, 5))

    print("\nTurnaround")
    print(revenue_cagr(-100, 200, 5))

    print("\nDecline To Loss")
    print(revenue_cagr(200, -100, 5))

    print("\nBoth Negative")
    print(revenue_cagr(-200, -100, 5))

    print("\nZero Base")
    print(revenue_cagr(0, 100, 5))

    print("\nInsufficient")
    print(revenue_cagr(100, 150, 2))