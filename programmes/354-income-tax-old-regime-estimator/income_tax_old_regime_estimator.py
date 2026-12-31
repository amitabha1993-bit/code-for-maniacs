"""354 Income Tax Old Regime Estimator.

Illustrative old-regime slabs after deductions (80C/80D/HRA combined input), rebate up to Rs.5 lakh, 4% cess.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
SLABS = [(250000,0),(500000,5),(1000000,20),(float("inf"),30)]  # illustrative
def old_regime_tax(gross_income, deductions=0):
    taxable = max(0, gross_income - deductions)
    tax, prev = 0.0, 0
    for limit, rate in SLABS:
        if taxable > prev:
            tax += (min(taxable, limit)-prev)*rate/100; prev = limit
    rebate = min(tax, 12500) if taxable <= 500000 else 0
    return {"gross":gross_income,"deductions":deductions,"taxable":taxable,
            "total_with_cess":round((tax-rebate)*1.04,2)}
