"""372 PPF Maturity Estimator.

PPF-style projection: annual deposit at an illustrative rate (default 7.1%) over 15 years, with optional extension blocks of 5 years.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def ppf_maturity(annual_deposit, rate_pct=7.1, years=15):
    if annual_deposit < 0 or years <= 0: raise ValueError("check inputs")
    balance = 0.0
    for _ in range(int(years)):
        balance = (balance+annual_deposit)*(1+rate_pct/100)
    invested = annual_deposit*int(years)
    return {"invested":invested,"maturity":round(balance,2),"interest":round(balance-invested,2)}
