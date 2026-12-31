"""366 Loan Effective Rate Calculator (with fees).

True cost of a loan after processing fees: solves the monthly IRR (bisection) on net disbursed amount vs EMI outflows.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def effective_rate(principal, annual_rate_pct, months, processing_fee=0):
    if principal <= processing_fee: raise ValueError("fee must be < principal")
    r = annual_rate_pct/1200
    emi = principal/months if r==0 else principal*r*(1+r)**months/((1+r)**months-1)
    net = principal-processing_fee
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo+hi)/2
        pv = emi*months if mid==0 else emi*(1-(1+mid)**-months)/mid
        if pv > net: lo = mid
        else: hi = mid
    monthly = (lo+hi)/2
    return {"emi":round(emi,2),"net_disbursed":net,
            "effective_annual_pct":round(((1+monthly)**12-1)*100,2),
            "nominal_annual_pct":annual_rate_pct}
