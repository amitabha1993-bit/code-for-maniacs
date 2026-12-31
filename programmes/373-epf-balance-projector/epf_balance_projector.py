"""373 EPF Balance Projector.

Projects EPF accumulation: employee 12% + employer 3.67% of basic (illustrative split), annual wage growth and interest credit.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def epf_projection(monthly_basic, years, interest_pct=8.25, wage_growth_pct=5):
    balance, contributed = 0.0, 0.0; basic = monthly_basic
    for _ in range(int(years)):
        yearly = basic*12*(0.12+0.0367)  # illustrative contribution split
        balance = (balance+yearly)*(1+interest_pct/100); contributed += yearly
        basic *= (1+wage_growth_pct/100)
    return {"contributed":round(contributed,2),"projected_balance":round(balance,2),
            "interest_earned":round(balance-contributed,2)}
