"""397 FEFO Batch Picker (Expiry-First).

Picks stock First-Expiry-First-Out across batches, skipping expired batches and reporting shortfall.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
from datetime import date
def fefo_pick(batches, qty_needed, today):
    today_d = date.fromisoformat(today)
    usable = sorted([b for b in batches if date.fromisoformat(b["expiry"]) >= today_d],
                    key=lambda b: b["expiry"])
    picks, remaining = [], qty_needed
    for b in usable:
        if remaining <= 0: break
        take = min(remaining, b["qty"])
        if take: picks.append({"batch":b["batch"],"qty":take,"expiry":b["expiry"]}); remaining -= take
    return {"picks":picks,"picked":qty_needed-remaining,"shortfall":remaining,
            "expired_batches_skipped":[b["batch"] for b in batches if date.fromisoformat(b["expiry"]) < today_d]}
