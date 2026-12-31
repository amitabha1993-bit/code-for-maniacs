"""338 GST-Inclusive Price Extractor.

Back-calculates the taxable base and embedded GST from a GST-inclusive (MRP-style) price.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def extract_gst(inclusive_amount, rate_pct):
    if inclusive_amount < 0 or rate_pct < 0: raise ValueError("values must be >= 0")
    base = round(inclusive_amount * 100 / (100 + rate_pct), 2)
    tax = round(inclusive_amount - base, 2)
    return {"inclusive": round(inclusive_amount,2), "base": base, "tax": tax, "rate_pct": rate_pct}
