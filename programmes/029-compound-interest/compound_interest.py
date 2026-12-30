"""Compound Interest - original, stdlib only."""
def compound(principal,rate_pct,years,n=1):
    return round(principal*(1+rate_pct/100/n)**(n*years),2)
