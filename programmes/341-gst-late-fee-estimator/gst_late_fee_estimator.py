"""341 GST Late Fee Estimator.

Illustrative late fee: Rs.50/day (Rs.20/day for nil returns), capped, plus optional interest on delayed tax payment.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def gst_late_fee(days_late, is_nil_return=False, tax_due=0, interest_rate_pct=18):
    if days_late < 0: raise ValueError("days_late >= 0")
    per_day, cap = (20, 500) if is_nil_return else (50, 5000)  # illustrative
    fee = min(days_late * per_day, cap)
    interest = round(tax_due * interest_rate_pct/100 * days_late/365, 2)
    return {"days_late": days_late, "late_fee": float(fee), "interest": interest,
            "total": round(fee + interest, 2)}
