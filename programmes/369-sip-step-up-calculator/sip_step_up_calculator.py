"""369 Step-Up SIP Calculator.

SIP whose monthly amount rises by a fixed percentage every year; simulated month by month.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def step_up_sip(starting_monthly, annual_step_up_pct, annual_return_pct, years):
    r = annual_return_pct/1200; balance, invested = 0.0, 0.0
    for year in range(int(years)):
        monthly = starting_monthly*(1+annual_step_up_pct/100)**year
        for _ in range(12):
            balance = balance*(1+r)+monthly; invested += monthly
    return {"invested":round(invested,2),"future_value":round(balance,2),
            "gains":round(balance-invested,2),
            "final_monthly":round(starting_monthly*(1+annual_step_up_pct/100)**(int(years)-1),2)}
