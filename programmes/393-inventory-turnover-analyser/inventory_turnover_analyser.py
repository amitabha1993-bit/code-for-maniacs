"""393 Inventory Turnover Analyser.

Inventory turnover ratio, days of inventory on hand, and gross-margin return on inventory (GMROI).

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def inventory_turnover(cogs, avg_inventory, gross_profit=None):
    if avg_inventory <= 0: raise ValueError("avg_inventory > 0")
    turnover = cogs/avg_inventory
    return {"turnover_ratio":round(turnover,2),
            "days_on_hand":round(365/turnover,1) if turnover else None,
            "gmroi":round(gross_profit/avg_inventory,2) if gross_profit is not None else None}
