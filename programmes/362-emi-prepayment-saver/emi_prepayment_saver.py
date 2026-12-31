"""362 EMI Prepayment Interest Saver.

Simulates a lump-sum prepayment at a chosen month (EMI unchanged, tenure shrinks) and reports interest and months saved.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def _simulate(principal, annual_rate_pct, months, prepay_month=None, prepay_amount=0):
    r = annual_rate_pct/1200
    emi = principal/months if r==0 else principal*r*(1+r)**months/((1+r)**months-1)
    balance, total_interest, m = principal, 0.0, 0
    while balance > 0.005 and m < months*3:
        m += 1; interest = balance*r; total_interest += interest
        balance -= min(balance, emi-interest)
        if prepay_month == m: balance = max(0.0, balance-prepay_amount)
    return round(total_interest,2), m
def prepayment_saving(principal, annual_rate_pct, months, prepay_month, prepay_amount):
    base_i, base_m = _simulate(principal, annual_rate_pct, months)
    new_i, new_m = _simulate(principal, annual_rate_pct, months, prepay_month, prepay_amount)
    return {"interest_without":base_i,"interest_with":new_i,
            "interest_saved":round(base_i-new_i,2),"months_saved":base_m-new_m}
