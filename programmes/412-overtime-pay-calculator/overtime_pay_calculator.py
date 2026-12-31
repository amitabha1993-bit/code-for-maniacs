"""412 Overtime Pay Calculator.

Overtime at double the ordinary hourly rate (illustrative factory-style rule), from monthly wages and standard hours.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def overtime_pay(monthly_wages, overtime_hours, standard_hours_per_month=208, multiplier=2.0):
    if overtime_hours < 0: raise ValueError("overtime_hours >= 0")
    hourly = monthly_wages/standard_hours_per_month
    return {"hourly_rate":round(hourly,2),"overtime_rate":round(hourly*multiplier,2),
            "overtime_pay":round(hourly*multiplier*overtime_hours,2)}
