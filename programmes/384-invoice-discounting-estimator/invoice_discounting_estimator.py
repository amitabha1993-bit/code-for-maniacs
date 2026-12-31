"""384 Invoice Discounting (Factoring) Estimator.

Net proceeds from discounting an invoice: advance percentage minus discount charge for the tenor and a processing fee.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def invoice_discounting(face_value, days_to_maturity, discount_rate_pct, advance_pct=90, fee_pct=0.5):
    if face_value <= 0 or days_to_maturity < 0: raise ValueError("check inputs")
    advance = face_value*advance_pct/100
    charge = round(face_value*discount_rate_pct/100*days_to_maturity/365, 2)
    fee = round(face_value*fee_pct/100, 2)
    return {"advance":round(advance,2),"discount_charge":charge,"fee":fee,
            "net_proceeds_now":round(advance-charge-fee,2),
            "balance_on_maturity":round(face_value-advance,2)}
