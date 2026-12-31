"""353 Income Tax New Regime Estimator.

Illustrative new-regime slabs with rebate up to Rs.7 lakh taxable income and 4% cess. Not tax advice; rates are illustrative.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
SLABS = [(300000,0),(700000,5),(1000000,10),(1200000,15),(1500000,20),(float("inf"),30)]
def new_regime_tax(taxable_income):
    if taxable_income < 0: raise ValueError("income >= 0")
    tax, prev = 0.0, 0
    for limit, rate in SLABS:
        if taxable_income > prev:
            tax += (min(taxable_income, limit)-prev)*rate/100; prev = limit
    rebate = min(tax, 25000) if taxable_income <= 700000 else 0  # illustrative
    total = round((tax-rebate)*1.04, 2)
    return {"taxable":taxable_income,"tax_before_rebate":round(tax,2),"rebate":round(rebate,2),
            "total_with_cess":total,"effective_rate_pct":round(total/taxable_income*100,2) if taxable_income else 0.0}
