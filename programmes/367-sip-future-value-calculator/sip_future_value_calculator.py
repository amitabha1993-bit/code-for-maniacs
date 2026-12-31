"""367 SIP Future Value Calculator.

Future value of a monthly SIP (end-of-month deposits) with invested amount and estimated gains.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def sip_future_value(monthly, annual_return_pct, years):
    if monthly < 0 or years <= 0: raise ValueError("check inputs")
    n = int(years*12); r = annual_return_pct/1200
    fv = monthly*n if r==0 else monthly*((1+r)**n-1)/r
    invested = monthly*n
    return {"invested":invested,"future_value":round(fv,2),"gains":round(fv-invested,2)}
