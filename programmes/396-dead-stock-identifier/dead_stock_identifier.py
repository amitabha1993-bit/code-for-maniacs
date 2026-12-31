"""396 Dead Stock Identifier.

Flags SKUs with no movement beyond a threshold (or zero sales with stock on hand) and totals the capital locked in them.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def dead_stock(items, threshold_days=180):
    dead = []
    for it in items:
        if it["stock_qty"] > 0 and it["days_since_last_sale"] >= threshold_days:
            dead.append({"sku":it["sku"],"stock_qty":it["stock_qty"],
                         "locked_value":round(it["stock_qty"]*it["unit_cost"],2),
                         "days_since_last_sale":it["days_since_last_sale"]})
    dead.sort(key=lambda x: x["locked_value"], reverse=True)
    return {"dead_items":dead,"count":len(dead),
            "total_locked_value":round(sum(d["locked_value"] for d in dead),2)}
