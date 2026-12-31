"""347 TDS on Salary Estimator.

Estimates annual tax on salary using illustrative new-regime slabs (with 4% cess) and the monthly TDS to deduct.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
SLABS = [(300000,0),(700000,5),(1000000,10),(1200000,15),(1500000,20),(float("inf"),30)]  # illustrative
def _slab_tax(income):
    tax, prev = 0.0, 0
    for limit, rate in SLABS:
        if income > prev: tax += (min(income, limit) - prev) * rate/100; prev = limit
    return tax
def tds_on_salary(annual_salary, deductions=0, months_remaining=12):
    taxable = max(0, annual_salary - deductions)
    annual_tax = round(_slab_tax(taxable) * 1.04, 2)  # illustrative cess
    return {"taxable": taxable, "annual_tax": annual_tax,
            "monthly_tds": round(annual_tax / max(1, months_remaining), 2)}
