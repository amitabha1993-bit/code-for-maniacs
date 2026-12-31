"""368 SIP Goal Planner.

Monthly SIP required to reach a target corpus, accounting for an existing lump sum growing alongside.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def required_sip(target, annual_return_pct, years, existing_corpus=0):
    if target <= 0 or years <= 0: raise ValueError("check inputs")
    n = int(years*12); r = annual_return_pct/1200
    grown_existing = existing_corpus*(1+r)**n
    gap = max(0.0, target-grown_existing)
    monthly = gap/n if r==0 else gap*r/((1+r)**n-1)
    return {"target":target,"grown_existing":round(grown_existing,2),
            "gap":round(gap,2),"required_monthly_sip":round(monthly,2)}
