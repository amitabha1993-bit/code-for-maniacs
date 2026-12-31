"""386 Debit Note Adjuster.

Applies a debit note (under-billing / price escalation) to an invoice: additional taxable value, GST and revised payable.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def apply_debit_note(invoice_taxable, gst_rate_pct, debit_taxable, already_paid=0):
    if min(invoice_taxable, debit_taxable) < 0: raise ValueError("values >= 0")
    revised_taxable = invoice_taxable+debit_taxable
    revised_total = round(revised_taxable*(1+gst_rate_pct/100),2)
    return {"revised_taxable":round(revised_taxable,2),
            "additional_gst":round(debit_taxable*gst_rate_pct/100,2),
            "additional_payable":round(debit_taxable*(1+gst_rate_pct/100),2),
            "revised_total":revised_total,
            "balance_due":round(max(0, revised_total-already_paid),2)}
