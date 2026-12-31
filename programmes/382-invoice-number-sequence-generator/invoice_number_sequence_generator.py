"""382 Invoice Number Sequence Generator.

Generates sequential invoice numbers with an Indian financial-year (Apr-Mar) segment, e.g. INV/2026-27/0007.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
from datetime import date
def financial_year(d):
    return f"{d.year}-{str(d.year+1)[-2:]}" if d.month >= 4 else f"{d.year-1}-{str(d.year)[-2:]}"
def next_invoice_number(prefix, last_sequence, on_date, width=4):
    d = date.fromisoformat(on_date)
    seq = last_sequence+1
    return {"invoice_number": f"{prefix}/{financial_year(d)}/{str(seq).zfill(width)}",
            "sequence": seq, "financial_year": financial_year(d)}
