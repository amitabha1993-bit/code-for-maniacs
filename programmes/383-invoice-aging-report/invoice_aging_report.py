"""383 Invoice Aging Report.

Buckets outstanding invoices into current / 1-30 / 31-60 / 61-90 / 90+ days overdue as of a report date, with totals and counts.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
from datetime import date
def aging_report(invoices, as_of):
    today = date.fromisoformat(as_of)
    buckets = {k:{"count":0,"amount":0.0} for k in ("current","1_30","31_60","61_90","90_plus")}
    for inv in invoices:
        days = (today-date.fromisoformat(inv["due_date"])).days
        key = "current" if days <= 0 else "1_30" if days <= 30 else "31_60" if days <= 60 else "61_90" if days <= 90 else "90_plus"
        buckets[key]["count"] += 1; buckets[key]["amount"] = round(buckets[key]["amount"]+inv["amount"],2)
    return {"as_of":as_of,"buckets":buckets,
            "total_outstanding":round(sum(b["amount"] for b in buckets.values()),2)}
