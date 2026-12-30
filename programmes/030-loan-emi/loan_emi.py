"""Loan EMI Calculator - original, stdlib only."""
def emi(principal,annual_rate_pct,months):
    r=annual_rate_pct/1200
    return round(principal*r*(1+r)**months/((1+r)**months-1),2) if r else round(principal/months,2)
