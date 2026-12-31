"""371 SWP Withdrawal Planner.

Systematic Withdrawal Plan simulation: monthly withdrawal from a corpus earning returns; reports ending balance or depletion month.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def swp_plan(corpus, monthly_withdrawal, annual_return_pct, years):
    r = annual_return_pct/1200; balance, withdrawn, depleted = corpus, 0.0, None
    for m in range(1, int(years*12)+1):
        balance *= (1+r)
        take = min(balance, monthly_withdrawal); balance -= take; withdrawn += take
        if balance <= 0.005 and depleted is None: depleted = m; break
    return {"total_withdrawn":round(withdrawn,2),"ending_balance":round(max(0,balance),2),
            "depleted_in_month":depleted,"sustainable":depleted is None}
