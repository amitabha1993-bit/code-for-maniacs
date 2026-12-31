"""380 Invoice Due Date Calculator.

Due date from payment terms (net days), optionally rolling forward past weekends to the next business day.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
from datetime import date, timedelta
def invoice_due_date(invoice_date, terms_days=30, business_days_only=False):
    d = date.fromisoformat(invoice_date)
    if terms_days < 0: raise ValueError("terms_days >= 0")
    due = d+timedelta(days=terms_days)
    if business_days_only:
        while due.weekday() >= 5: due += timedelta(days=1)
    return {"invoice_date":invoice_date,"due_date":due.isoformat(),
            "due_weekday":due.strftime("%A"),"terms_days":terms_days}
