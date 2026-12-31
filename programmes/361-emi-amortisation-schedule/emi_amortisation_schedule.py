"""361 EMI Amortisation Schedule Generator.

Full month-by-month amortisation schedule (opening, interest, principal, closing) for a reducing-balance loan.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def emi_schedule(principal, annual_rate_pct, months):
    if principal <= 0 or months <= 0 or annual_rate_pct < 0: raise ValueError("check inputs")
    r = annual_rate_pct/1200
    emi = principal/months if r == 0 else principal*r*(1+r)**months/((1+r)**months-1)
    rows, balance = [], principal
    for m in range(1, months+1):
        interest = round(balance*r, 2)
        principal_part = round(min(balance, emi-interest), 2) if m < months else round(balance,2)
        closing = round(balance-principal_part, 2)
        rows.append({"month":m,"opening":round(balance,2),"emi":round(interest+principal_part,2),
                     "interest":interest,"principal":principal_part,"closing":closing})
        balance = closing
    return {"emi":round(emi,2),"schedule":rows,
            "total_interest":round(sum(x["interest"] for x in rows),2)}
