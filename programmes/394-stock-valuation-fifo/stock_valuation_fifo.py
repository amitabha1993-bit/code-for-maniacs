"""394 Stock Valuation (FIFO).

FIFO issue costing: consumes oldest purchase layers first and values the remaining stock.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def fifo_issue(layers, issue_qty):
    stock = [dict(x) for x in layers]
    available = sum(x["qty"] for x in stock)
    if issue_qty > available: raise ValueError("insufficient stock")
    remaining, cost = issue_qty, 0.0
    for layer in stock:
        take = min(remaining, layer["qty"])
        cost += take*layer["rate"]; layer["qty"] -= take; remaining -= take
        if remaining == 0: break
    closing = [x for x in stock if x["qty"] > 0]
    return {"issue_cost":round(cost,2),"closing_layers":closing,
            "closing_value":round(sum(x["qty"]*x["rate"] for x in closing),2)}
