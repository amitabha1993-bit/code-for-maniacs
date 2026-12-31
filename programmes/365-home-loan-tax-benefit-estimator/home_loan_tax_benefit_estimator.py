"""365 Home Loan Tax Benefit Estimator.

Illustrative home-loan deductions: principal capped at Rs.1.5 lakh and interest at Rs.2 lakh, valued at the borrower's marginal rate.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def home_loan_benefit(principal_paid, interest_paid, marginal_rate_pct,
                      principal_cap=150000, interest_cap=200000):
    p = min(principal_paid, principal_cap); i = min(interest_paid, interest_cap)
    deduction = p+i
    return {"principal_deduction":p,"interest_deduction":i,"total_deduction":deduction,
            "tax_saved":round(deduction*marginal_rate_pct/100,2)}
