"""413 Attendance & Loss-of-Pay Deduction.

Pro-rata salary for payable days in a month: LOP deduction, paid-leave credit and net payable gross.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def lop_deduction(monthly_gross, days_in_month, lop_days, paid_leave_days=0):
    if not (28 <= days_in_month <= 31): raise ValueError("days_in_month 28-31")
    if lop_days < 0 or lop_days > days_in_month: raise ValueError("lop_days out of range")
    per_day = monthly_gross/days_in_month
    deduction = round(per_day*lop_days,2)
    return {"per_day":round(per_day,2),"payable_days":days_in_month-lop_days,
            "lop_deduction":deduction,"payable_gross":round(monthly_gross-deduction,2),
            "paid_leave_days":paid_leave_days}
