"""408 PF & ESI Contribution Calculator.

Employer + employee PF (12%/12% with EPS split note) and ESI (0.75%/3.25%) contributions at illustrative ceilings.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def pf_esi(basic_plus_da, gross_wages):
    pf_wage = min(basic_plus_da, 15000)  # illustrative ceiling
    employee_pf = round(pf_wage*0.12,2)
    eps = round(pf_wage*0.0833,2)        # illustrative pension portion of employer share
    employer_pf = round(pf_wage*0.12,2)
    esi_applies = gross_wages <= 21000   # illustrative ceiling
    return {"employee_pf":employee_pf,"employer_pf_total":employer_pf,
            "employer_eps_portion":eps,"employer_epf_portion":round(employer_pf-eps,2),
            "esi_applies":esi_applies,
            "employee_esi":round(gross_wages*0.0075,2) if esi_applies else 0.0,
            "employer_esi":round(gross_wages*0.0325,2) if esi_applies else 0.0}
