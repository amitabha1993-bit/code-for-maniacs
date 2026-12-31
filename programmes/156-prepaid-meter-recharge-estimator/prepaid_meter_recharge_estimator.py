"""Prepaid Meter Recharge Estimator (programme 156, code-for-maniacs).

Units received for a recharge after fixed charges/duty, and days of backup at daily usage.
Stdlib only. Run directly for a demo:  python3 prepaid_meter_recharge_estimator.py
"""
import math


def prepaid(recharge, rate=7.0, fixed_deduction=60, duty_percent=5, daily_kwh=12):
    if recharge <= fixed_deduction or rate <= 0 or daily_kwh <= 0: raise ValueError("recharge too small or invalid")
    net = (recharge-fixed_deduction)/(1+duty_percent/100)
    units = net/rate
    return {"net_amount": round(net,2), "units_kwh": round(units,2),
            "days_backup": round(units/daily_kwh,1), "low_balance_alert_kwh": round(daily_kwh*2,1)}


if __name__ == "__main__":
    print(prepaid(1000))
