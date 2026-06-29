"""
Sprint 2 - Day 11
Cash Flow KPIs Engine
"""

# ==========================================================
# FREE CASH FLOW
# ==========================================================
def free_cash_flow(cfo, cfi):
    cfo = float(str(cfo).replace(",", "").replace("(", "-").replace(")", ""))
    cfi = float(str(cfi).replace(",", "").replace("(", "-").replace(")", ""))
    return round(cfo + cfi, 2)

# ==========================================================
# CFO QUALITY SCORE
# ==========================================================
def cfo_quality_score(cfo_list, pat_list):
    """
    Average CFO / PAT over 5 years
    """

    if len(pat_list) == 0:
        return None

    ratios = []

    for cfo, pat in zip(cfo_list, pat_list):
        if pat == 0:
            continue
        ratios.append(cfo / pat)

    if len(ratios) == 0:
        return None

    avg = sum(ratios) / len(ratios)

    if avg > 1.0:
        return "High"
    elif avg >= 0.5:
        return "Moderate"
    else:
        return "Accrual Risk"


# ==========================================================
# CAPEX INTENSITY
# ==========================================================
def capex_intensity(investing, sales):
    investing = float(str(investing).replace(",", "").replace("(", "-").replace(")", ""))
    sales = float(str(sales).replace(",", "").replace("(", "-").replace(")", ""))
    if sales == 0:
        return 0
    return round(abs(investing) / sales, 4)
# ==========================================================
# FCF CONVERSION RATE
# ==========================================================
def fcf_conversion_rate(fcf, op_profit):
    fcf = float(str(fcf).replace(",", "").replace("(", "-").replace(")", ""))
    op_profit = float(str(op_profit).replace(",", "").replace("(", "-").replace(")", ""))
    if op_profit == 0:
        return 0
    return round(fcf / op_profit, 4)



# ==========================================================
# CAPITAL ALLOCATION PATTERN
# ==========================================================
def capital_allocation_pattern(operating, investing, financing):
    operating = float(str(operating).replace(",", "").replace("(", "-").replace(")", ""))
    investing = float(str(investing).replace(",", "").replace("(", "-").replace(")", ""))
    financing = float(str(financing).replace(",", "").replace("(", "-").replace(")", ""))

    if operating > 0 and investing < 0:
        return "Reinvestor"
    elif operating > 0 and financing > 0:
        return "Growth funded"
    else:
        return "Other"

# ==========================================================
# CSV GENERATION HELPER (placeholder logic)
# ==========================================================
def generate_capital_allocation_csv(data):
    """
    Expected columns:
    company_id, year, cfo, cfi, cff
    """

    results = []

    for row in data:
        pattern = capital_allocation_pattern(
            row["cfo"], row["cfi"], row["cff"]
        )

        results.append({
            "company_id": row["company_id"],
            "year": row["year"],
            "pattern_label": pattern
        })

    return results


# ==========================================================
# TEST RUN
# ==========================================================
if __name__ == "__main__":

    print("Free Cash Flow:", free_cash_flow(100, -50))

    print("CapEx Intensity:", capex_intensity(-200, 1000))

    print("FCF Conversion:", fcf_conversion_rate(500, 1000))

    print("Capital Pattern:", capital_allocation_pattern(100, -50, -20))
def clean_num(x):
    try:
        return float(str(x).replace(",", "").replace("(", "-").replace(")", "").strip())
    except:
        return 0.0    