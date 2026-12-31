"""343 GST E-Invoice Payload Builder.

Builds and validates a simplified e-invoice JSON-style payload (seller/buyer GSTIN shape, item totals, GST split) ready for an IRP-style API.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def build_einvoice(seller_gstin, buyer_gstin, invoice_no, items):
    for g in (seller_gstin, buyer_gstin):
        if len(g) != 15 or not g[:2].isdigit(): raise ValueError("GSTIN must be 15 chars, state code first")
    if not invoice_no or not items: raise ValueError("invoice_no and items required")
    intra = seller_gstin[:2] == buyer_gstin[:2]
    lines, taxable, tax = [], 0.0, 0.0
    for it in items:
        amt = round(it["qty"] * it["unit_price"], 2); t = round(amt * it["rate_pct"]/100, 2)
        lines.append({**it, "taxable": amt, "tax": t}); taxable += amt; tax += t
    return {"Version":"1.1","DocNo":invoice_no,"SellerGstin":seller_gstin,"BuyerGstin":buyer_gstin,
            "IntraState":intra,"Items":lines,"TaxableValue":round(taxable,2),
            "Cgst":round(tax/2,2) if intra else 0.0,"Sgst":round(tax-tax/2,2) if intra else 0.0,
            "Igst":0.0 if intra else round(tax,2),"Total":round(taxable+tax,2)}
