"""381 Invoice Late Payment Interest Calculator.

Simple interest on an overdue invoice at an agreed/MSME-style illustrative annual rate, after a grace period.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def late_payment_interest(amount, days_overdue, annual_rate_pct=18, grace_days=0):
    chargeable = max(0, days_overdue-grace_days)
    interest = round(amount*annual_rate_pct/100*chargeable/365, 2)
    return {"amount":amount,"chargeable_days":chargeable,"interest":interest,
            "total_payable":round(amount+interest,2)}
