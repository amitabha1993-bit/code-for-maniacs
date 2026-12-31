"""355 Tax Regime Comparator (Old vs New).

Compares illustrative old vs new regime tax for a given income and deduction level and recommends the cheaper one with the saving.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
NEW = [(300000,0),(700000,5),(1000000,10),(1200000,15),(1500000,20),(float("inf"),30)]
OLD = [(250000,0),(500000,5),(1000000,20),(float("inf"),30)]
def _tax(income, slabs):
    tax, prev = 0.0, 0
    for limit, rate in slabs:
        if income > prev: tax += (min(income,limit)-prev)*rate/100; prev = limit
    return round(tax*1.04, 2)
def compare_regimes(gross_income, deductions=0):
    new_tax = _tax(gross_income, NEW); old_tax = _tax(max(0,gross_income-deductions), OLD)
    better = "new" if new_tax <= old_tax else "old"
    return {"new_regime_tax":new_tax,"old_regime_tax":old_tax,"better":better,
            "saving":round(abs(new_tax-old_tax),2)}
