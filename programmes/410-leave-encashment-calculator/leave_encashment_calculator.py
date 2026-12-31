"""410 Leave Encashment Calculator.

Encashment value of unused leave days at basic+DA/26 per day (illustrative divisor), with optional tax-free limit flag.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def leave_encashment(monthly_basic_plus_da, leave_days, divisor=26, tax_free_limit=2500000):
    if leave_days < 0: raise ValueError("leave_days >= 0")
    per_day = monthly_basic_plus_da/divisor
    amount = round(per_day*leave_days,2)
    return {"per_day_rate":round(per_day,2),"leave_days":leave_days,"amount":amount,
            "within_illustrative_tax_free_limit":amount <= tax_free_limit}
