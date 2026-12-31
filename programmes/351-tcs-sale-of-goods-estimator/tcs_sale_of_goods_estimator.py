"""351 TCS on Sale of Goods Estimator.

Illustrative TCS (0.1%) on sale consideration above a Rs.50 lakh threshold, with PAN-based higher rate option.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def tcs_estimate(sale_amount, threshold=5000000, rate_pct=0.1, pan_available=True):
    effective = rate_pct if pan_available else max(rate_pct, 1.0)  # illustrative
    taxable = max(0, sale_amount - threshold)
    return {"sale_amount": sale_amount, "taxable_above_threshold": taxable,
            "rate_pct": effective, "tcs": round(taxable * effective/100, 2)}
