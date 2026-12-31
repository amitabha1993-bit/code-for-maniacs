"""BOQ Labour Estimator (programme 159, code-for-maniacs).

Man-days and labour cost from quantities and productivity norms per item.
Stdlib only. Run directly for a demo:  python3 boq_labour_estimator.py
"""
import math


def labour_boq(items, wage_per_day=800):
    """items: list of (name, quantity, units_per_manday)."""
    if not items or wage_per_day <= 0: raise ValueError("invalid input")
    rows, total_days = [], 0.0
    for name, qty, productivity in items:
        if qty < 0 or productivity <= 0: raise ValueError(f"bad item {name}")
        days = qty/productivity; total_days += days
        rows.append({"item": name, "man_days": round(days,2), "cost": round(days*wage_per_day,2)})
    return {"rows": rows, "total_man_days": round(total_days,2),
            "total_cost": round(total_days*wage_per_day,2), "crew_days_6_men": round(total_days/6,1)}


if __name__ == "__main__":
    print(labour_boq([('Cable laying (m)',500,50),('DB fixing',12,2)]))
