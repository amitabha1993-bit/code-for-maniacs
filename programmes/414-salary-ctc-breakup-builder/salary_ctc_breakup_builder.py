"""414 Salary CTC Breakup Builder.

Splits annual CTC into basic (40%), HRA (50% of basic), employer PF, gratuity accrual and special allowance balancing figure.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def ctc_breakup(annual_ctc, basic_pct=40, hra_pct_of_basic=50):
    basic = annual_ctc*basic_pct/100
    hra = basic*hra_pct_of_basic/100
    employer_pf = min(basic/12, 15000)*0.12*12  # illustrative ceiling
    gratuity = basic*15/26/12                   # one-year accrual, illustrative
    special = annual_ctc-basic-hra-employer_pf-gratuity
    if special < 0: raise ValueError("CTC too low for this structure")
    monthly_gross = (basic+hra+special)/12
    return {"annual_ctc":annual_ctc,"basic_annual":round(basic,2),"hra_annual":round(hra,2),
            "employer_pf_annual":round(employer_pf,2),"gratuity_accrual":round(gratuity,2),
            "special_allowance_annual":round(special,2),
            "approx_monthly_gross":round(monthly_gross,2)}
