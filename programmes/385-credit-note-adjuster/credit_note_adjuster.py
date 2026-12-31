"""385 Credit Note Adjuster.

Applies a credit note (goods return / rate difference) to an invoice: net payable and GST reversal at the original rate.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def apply_credit_note(invoice_taxable, gst_rate_pct, credit_taxable, already_paid=0):
    if credit_taxable > invoice_taxable: raise ValueError("credit exceeds invoice")
    net_taxable = invoice_taxable-credit_taxable
    net_total = round(net_taxable*(1+gst_rate_pct/100),2)
    return {"net_taxable":round(net_taxable,2),
            "gst_reversed":round(credit_taxable*gst_rate_pct/100,2),
            "net_payable":net_total,
            "refund_due":round(max(0, already_paid-net_total),2),
            "balance_due":round(max(0, net_total-already_paid),2)}
