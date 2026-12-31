"""337 GST Split Calculator (CGST/SGST vs IGST).

Splits GST into CGST+SGST for intra-state supply or IGST for inter-state supply, with paise-exact rounding so the parts sum to the total tax.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def gst_split(amount, rate_pct, intra_state=True):
    if amount < 0 or rate_pct < 0: raise ValueError("amount and rate must be >= 0")
    tax = round(amount * rate_pct / 100, 2)
    if intra_state:
        cgst = round(tax / 2, 2); sgst = round(tax - cgst, 2); igst = 0.0
    else:
        cgst = sgst = 0.0; igst = tax
    return {"base": round(amount,2), "cgst": cgst, "sgst": sgst, "igst": igst,
            "total_tax": tax, "total": round(amount + tax, 2)}
