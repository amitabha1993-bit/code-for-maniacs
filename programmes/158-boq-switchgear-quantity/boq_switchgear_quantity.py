"""BOQ Switchgear Quantity Estimator (programme 158, code-for-maniacs).

Counts MCCBs/MCBs/contactors from a feeder list grouped by rating.
Stdlib only. Run directly for a demo:  python3 boq_switchgear_quantity.py
"""
import math


def switchgear_boq(feeders):
    """feeders: list of (rating_a, qty, device)."""
    if not feeders: raise ValueError("no feeders")
    totals = {}
    for rating, qty, device in feeders:
        if rating <= 0 or qty <= 0: raise ValueError("bad feeder")
        key = f"{device} {rating}A"
        totals[key] = totals.get(key, 0)+qty
    return {"items": dict(sorted(totals.items())), "total_devices": sum(totals.values()),
            "distinct_items": len(totals)}


if __name__ == "__main__":
    print(switchgear_boq([(100,2,'MCCB'),(32,12,'MCB'),(100,1,'MCCB')]))
