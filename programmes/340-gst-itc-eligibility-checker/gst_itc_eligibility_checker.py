"""340 GST Input Tax Credit Eligibility Checker.

Estimates eligible ITC after blocked-credit percentage and apportionment for taxable vs exempt use (illustrative rules).

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def eligible_itc(invoice_tax, blocked_pct=0, taxable_use_pct=100):
    if invoice_tax < 0 or not (0 <= blocked_pct <= 100) or not (0 <= taxable_use_pct <= 100):
        raise ValueError("check inputs")
    after_block = invoice_tax * (1 - blocked_pct/100)
    eligible = round(after_block * taxable_use_pct/100, 2)
    return {"invoice_tax": round(invoice_tax,2), "eligible_itc": eligible,
            "ineligible": round(invoice_tax - eligible, 2),
            "fully_eligible": eligible == round(invoice_tax,2)}
