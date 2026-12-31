"""356 HRA Exemption Calculator.

HRA exemption as the least of actual HRA, rent minus 10% of basic, and 50% (metro) / 40% (non-metro) of basic — annual figures.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def hra_exemption(annual_basic, annual_hra, annual_rent, metro=True):
    if min(annual_basic, annual_hra, annual_rent) < 0: raise ValueError("values >= 0")
    options = {"actual_hra": annual_hra,
               "rent_minus_10pct_basic": max(0, annual_rent - 0.10*annual_basic),
               "pct_of_basic": (0.50 if metro else 0.40) * annual_basic}
    exempt = round(min(options.values()), 2)
    return {"exempt": exempt, "taxable_hra": round(annual_hra-exempt,2),
            "limiting_factor": min(options, key=options.get)}
