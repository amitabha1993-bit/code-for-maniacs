"""AMC Cost Estimator (programme 170, code-for-maniacs).

Annual maintenance contract price from equipment list, visit frequency and spares cover.
Stdlib only. Run directly for a demo:  python3 amc_cost_estimator.py
"""
import math


def amc_cost(equipment, visits_per_year=4, visit_charge=5000, spares_percent=0):
    """equipment: list of (name, qty, amc_rate_each)."""
    if not equipment or visits_per_year <= 0: raise ValueError("invalid input")
    base = sum(qty*rate for _, qty, rate in equipment)
    visits = visits_per_year*visit_charge
    spares = base*spares_percent/100
    total = base+visits+spares
    return {"equipment_amc": base, "visits_cost": visits, "spares_cover": round(spares,2),
            "annual_total": round(total,2), "monthly_equivalent": round(total/12,2)}


if __name__ == "__main__":
    print(amc_cost([('AC 1.5TR',10,3500),('DG 125kVA',1,45000)]))
