"""376 Recurring Deposit Maturity Calculator.

RD maturity simulated monthly: deposit at month start, interest credited monthly at the annual rate/12.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def rd_maturity(monthly_deposit, annual_rate_pct, months):
    if monthly_deposit < 0 or months <= 0: raise ValueError("check inputs")
    r = annual_rate_pct/1200; balance = 0.0
    for _ in range(int(months)):
        balance = (balance+monthly_deposit)*(1+r)
    invested = monthly_deposit*int(months)
    return {"invested":invested,"maturity":round(balance,2),"interest":round(balance-invested,2)}
