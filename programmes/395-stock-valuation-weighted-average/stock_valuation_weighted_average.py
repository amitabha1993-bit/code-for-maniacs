"""395 Stock Valuation (Weighted Average).

Moving weighted-average costing across a sequence of receipts and issues, with closing stock value.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def weighted_average(transactions):
    qty, value, issues = 0.0, 0.0, []
    for tx in transactions:
        if tx["type"] == "receipt":
            qty += tx["qty"]; value += tx["qty"]*tx["rate"]
        elif tx["type"] == "issue":
            if tx["qty"] > qty: raise ValueError("insufficient stock")
            avg = value/qty if qty else 0
            cost = round(tx["qty"]*avg,2); issues.append(cost)
            qty -= tx["qty"]; value -= cost
        else: raise ValueError("type must be receipt/issue")
    return {"closing_qty":qty,"closing_value":round(value,2),
            "avg_rate":round(value/qty,2) if qty else 0.0,"issue_costs":issues}
