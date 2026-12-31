"""375 Fixed Deposit Maturity Calculator.

FD maturity with quarterly compounding and illustrative 10% TDS on interest above Rs.40,000.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def fd_maturity(principal, annual_rate_pct, years, tds_threshold=40000, tds_rate_pct=10):
    if principal < 0 or years <= 0: raise ValueError("check inputs")
    maturity = principal*(1+annual_rate_pct/400)**(4*years)
    interest = maturity-principal
    tds = round(interest*tds_rate_pct/100,2) if interest > tds_threshold else 0.0
    return {"maturity":round(maturity,2),"interest":round(interest,2),
            "tds_illustrative":tds,"net_maturity":round(maturity-tds,2)}
