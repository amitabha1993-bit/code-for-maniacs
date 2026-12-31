"""360 Professional Tax Slab Calculator (WB-style).

Illustrative West-Bengal-style monthly professional tax slabs based on monthly salary, with annual total.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
SLABS = [(10000,0),(15000,110),(25000,130),(40000,150),(float("inf"),200)]  # illustrative WB-style
def professional_tax(monthly_salary):
    if monthly_salary < 0: raise ValueError("salary >= 0")
    for limit, tax in SLABS:
        if monthly_salary <= limit:
            return {"monthly_salary":monthly_salary,"monthly_ptax":tax,"annual_ptax":tax*12}
