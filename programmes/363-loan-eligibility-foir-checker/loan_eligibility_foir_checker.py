"""363 Loan Eligibility FOIR Checker.

Fixed-Obligation-to-Income check: total EMIs vs a maximum FOIR percentage of monthly income, plus max additional EMI headroom.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def foir_check(monthly_income, existing_emis, proposed_emi=0, max_foir_pct=50):
    if monthly_income <= 0: raise ValueError("income > 0")
    total = existing_emis + proposed_emi
    foir = round(total/monthly_income*100, 2)
    return {"foir_pct":foir,"eligible":foir <= max_foir_pct,
            "max_additional_emi":round(max(0, monthly_income*max_foir_pct/100-existing_emis),2)}
