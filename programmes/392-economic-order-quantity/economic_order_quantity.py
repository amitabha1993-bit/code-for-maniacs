"""392 Economic Order Quantity (EOQ).

EOQ balancing ordering vs holding cost, with orders per year, cycle days and total relevant cost at the optimum.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
import math
def eoq(annual_demand, ordering_cost, holding_cost_per_unit_year):
    if min(annual_demand, ordering_cost, holding_cost_per_unit_year) <= 0:
        raise ValueError("inputs must be > 0")
    q = math.sqrt(2*annual_demand*ordering_cost/holding_cost_per_unit_year)
    orders = annual_demand/q
    total = orders*ordering_cost + q/2*holding_cost_per_unit_year
    return {"eoq":round(q,2),"orders_per_year":round(orders,2),
            "cycle_days":round(365/orders,1),"total_relevant_cost":round(total,2)}
