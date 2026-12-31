"""379 XIRR Calculator.

XIRR for dated cash flows (investments negative, redemptions positive) solved by bisection on the annual rate.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
from datetime import date
def xirr(cashflows):
    flows = sorted((date.fromisoformat(d), amt) for d, amt in cashflows)
    if len(flows) < 2: raise ValueError("need at least 2 cash flows")
    start = flows[0][0]
    def npv(rate):
        return sum(amt/(1+rate)**((d-start).days/365) for d, amt in flows)
    lo, hi = -0.99, 10.0
    if npv(lo)*npv(hi) > 0: raise ValueError("no sign change; cannot solve")
    for _ in range(200):
        mid = (lo+hi)/2
        if npv(lo)*npv(mid) <= 0: hi = mid
        else: lo = mid
    return {"xirr_pct": round((lo+hi)/2*100, 2), "net_cashflow": round(sum(a for _,a in flows),2)}
