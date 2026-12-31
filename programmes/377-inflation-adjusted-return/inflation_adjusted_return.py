"""377 Inflation-Adjusted (Real) Return Calculator.

Real return via the Fisher equation and the future cost of today's expense at a given inflation rate.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def real_return(nominal_pct, inflation_pct, years=1, amount_today=100000):
    real = ((1+nominal_pct/100)/(1+inflation_pct/100)-1)*100
    future_cost = amount_today*(1+inflation_pct/100)**years
    return {"real_return_pct":round(real,2),"future_cost":round(future_cost,2),
            "purchasing_power_of_amount":round(amount_today/(1+inflation_pct/100)**years,2)}
