"""407 Payroll Gross-to-Net Calculator.

Monthly gross-to-net: PF, ESI (if within illustrative wage ceiling), professional tax and TDS deductions itemised.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def gross_to_net(basic, hra=0, allowances=0, tds=0, professional_tax=200):
    gross = basic+hra+allowances
    pf = round(min(basic, 15000)*0.12, 2)          # illustrative wage ceiling
    esi = round(gross*0.0075, 2) if gross <= 21000 else 0.0  # illustrative
    deductions = round(pf+esi+professional_tax+tds, 2)
    return {"gross":gross,"pf":pf,"esi":esi,"professional_tax":professional_tax,
            "tds":tds,"total_deductions":deductions,"net_pay":round(gross-deductions,2)}
