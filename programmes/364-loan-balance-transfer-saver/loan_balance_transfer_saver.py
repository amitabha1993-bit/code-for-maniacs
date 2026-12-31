"""364 Loan Balance Transfer Saver.

Compares remaining interest on the current loan vs transferring the balance at a lower rate (same tenure), net of transfer fees.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def _total_interest(principal, annual_rate_pct, months):
    r = annual_rate_pct/1200
    emi = principal/months if r==0 else principal*r*(1+r)**months/((1+r)**months-1)
    return emi*months-principal, emi
def balance_transfer(outstanding, current_rate_pct, new_rate_pct, remaining_months, transfer_fee=0):
    old_i, old_emi = _total_interest(outstanding, current_rate_pct, remaining_months)
    new_i, new_emi = _total_interest(outstanding, new_rate_pct, remaining_months)
    gross = old_i-new_i
    return {"old_emi":round(old_emi,2),"new_emi":round(new_emi,2),
            "gross_saving":round(gross,2),"net_saving":round(gross-transfer_fee,2),
            "worth_it": gross > transfer_fee}
