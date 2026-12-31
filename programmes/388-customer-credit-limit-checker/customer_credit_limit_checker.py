"""388 Customer Credit Limit Checker.

Credit decision for a new order: utilisation of the credit limit, overdue blocking, and maximum order value allowed.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def credit_check(credit_limit, outstanding, overdue_amount, new_order_value, block_if_overdue=True):
    projected = outstanding+new_order_value
    blocked = block_if_overdue and overdue_amount > 0
    approved = (not blocked) and projected <= credit_limit
    return {"approved":approved,"blocked_for_overdue":blocked,
            "utilisation_pct":round(projected/credit_limit*100,2) if credit_limit else None,
            "headroom":round(max(0, credit_limit-outstanding),2),
            "reason":"overdue pending" if blocked else "within limit" if approved else "limit exceeded"}
