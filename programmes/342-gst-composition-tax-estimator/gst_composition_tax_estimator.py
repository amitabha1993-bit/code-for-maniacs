"""342 GST Composition Scheme Tax Estimator.

Illustrative composition rates by business type (trader/manufacturer 1%, restaurant 5%, service 6%) with turnover eligibility ceilings.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
RATES = {"trader":1.0, "manufacturer":1.0, "restaurant":5.0, "service":6.0}  # illustrative
CEILINGS = {"trader":15000000, "manufacturer":15000000, "restaurant":15000000, "service":5000000}
def composition_tax(turnover, business_type):
    if business_type not in RATES: raise ValueError("unknown business_type")
    if turnover < 0: raise ValueError("turnover >= 0")
    rate = RATES[business_type]
    return {"turnover": turnover, "rate_pct": rate, "tax": round(turnover*rate/100,2),
            "eligible": turnover <= CEILINGS[business_type], "ceiling": CEILINGS[business_type]}
