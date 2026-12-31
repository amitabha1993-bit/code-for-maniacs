"""374 NPS Corpus & Pension Estimator.

NPS-style estimate: monthly contribution to age 60, corpus split between lump sum and annuity (illustrative), estimated monthly pension.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def nps_estimate(monthly, current_age, annual_return_pct=10, annuity_pct=40, annuity_rate_pct=7.5):
    years = 60-current_age
    if years <= 0: raise ValueError("current_age must be < 60")
    r = annual_return_pct/1200; n = years*12
    corpus = monthly*n if r==0 else monthly*((1+r)**n-1)/r
    annuity = corpus*annuity_pct/100
    return {"years":years,"invested":monthly*n,"corpus":round(corpus,2),
            "lump_sum":round(corpus-annuity,2),"annuity_amount":round(annuity,2),
            "monthly_pension":round(annuity*annuity_rate_pct/100/12,2)}
