"""411 Statutory Bonus Estimator.

Illustrative Payment-of-Bonus style estimate: 8.33%-20% of wages capped at a Rs.7,000/month calculation ceiling, eligibility wage limit.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def bonus_estimate(monthly_wages, bonus_pct=8.33, months_worked=12,
                  calc_ceiling=7000, eligibility_ceiling=21000):
    if not (8.33 <= bonus_pct <= 20): raise ValueError("bonus_pct must be 8.33-20 (illustrative)")
    eligible = monthly_wages <= eligibility_ceiling
    base = min(monthly_wages, calc_ceiling)*months_worked
    return {"eligible":eligible,"calculation_base":base,
            "bonus":round(base*bonus_pct/100,2) if eligible else 0.0}
