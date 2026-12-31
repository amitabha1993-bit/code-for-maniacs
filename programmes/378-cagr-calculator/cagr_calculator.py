"""378 CAGR Calculator.

Compound annual growth rate between two values, plus absolute return and a doubling-time estimate (rule of 72 cross-check).

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
import math
def cagr(begin_value, end_value, years):
    if begin_value <= 0 or end_value < 0 or years <= 0: raise ValueError("check inputs")
    rate = (end_value/begin_value)**(1/years)-1
    return {"cagr_pct":round(rate*100,2),
            "absolute_return_pct":round((end_value/begin_value-1)*100,2),
            "doubling_years":round(math.log(2)/math.log(1+rate),2) if rate > 0 else None}
