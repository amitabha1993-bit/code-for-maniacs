"""Critical Spares Inventory Planner (programme 171, code-for-maniacs).

Reorder point and safety stock from lead time, usage rate and criticality.
Stdlib only. Run directly for a demo:  python3 spares_inventory_planner.py
"""
import math


def spares_plan(monthly_usage, lead_time_days, criticality="medium", current_stock=0):
    factor = {"low":0.5,"medium":1.0,"high":1.5,"critical":2.0}.get(criticality)
    if factor is None or monthly_usage < 0 or lead_time_days <= 0: raise ValueError("invalid input")
    daily = monthly_usage/30
    lead_demand = daily*lead_time_days
    safety = lead_demand*factor
    reorder = lead_demand+safety
    return {"reorder_point": math.ceil(reorder), "safety_stock": math.ceil(safety),
            "order_now": current_stock <= reorder,
            "suggested_order_qty": max(0, math.ceil(reorder*2-current_stock))}


if __name__ == "__main__":
    print(spares_plan(20, 15, 'critical', current_stock=8))
