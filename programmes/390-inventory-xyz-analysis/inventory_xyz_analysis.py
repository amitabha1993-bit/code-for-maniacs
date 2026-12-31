"""390 Inventory XYZ Demand Variability Analysis.

XYZ classification by coefficient of variation of monthly demand: X stable (CV<0.5), Y variable (<1.0), Z erratic.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
import statistics
def xyz_analysis(demand_by_item):
    result = []
    for name, demand in demand_by_item.items():
        if len(demand) < 2: raise ValueError("need at least 2 periods per item")
        mean = statistics.mean(demand)
        cv = statistics.pstdev(demand)/mean if mean else float("inf")
        cls = "X" if cv < 0.5 else "Y" if cv < 1.0 else "Z"
        result.append({"name":name,"mean_demand":round(mean,2),"cv":round(cv,3),"class":cls})
    return sorted(result, key=lambda x: x["cv"])
