"""387 Payment Allocation Engine (FIFO).

Allocates a lump-sum receipt across open invoices oldest-due-first, reporting per-invoice allocation and leftover advance.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def allocate_payment(invoices, payment):
    if payment < 0: raise ValueError("payment >= 0")
    ordered = sorted(invoices, key=lambda x: x["due_date"])
    remaining, allocations = payment, []
    for inv in ordered:
        allocated = round(min(remaining, inv["balance"]),2); remaining = round(remaining-allocated,2)
        allocations.append({"invoice":inv["id"],"allocated":allocated,
                            "new_balance":round(inv["balance"]-allocated,2),
                            "status":"paid" if allocated >= inv["balance"] else "part_paid" if allocated else "open"})
    return {"allocations":allocations,"unallocated_advance":remaining}
