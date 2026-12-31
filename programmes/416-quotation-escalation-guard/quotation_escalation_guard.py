"""416 Quotation Validity & Escalation Guard.

Checks whether a quotation is still valid and applies a monthly price-escalation clause after validity expiry, protecting margin.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
from datetime import date
def quotation_status(quoted_amount, quote_date, validity_days, today,
                     escalation_pct_per_month=1.0, cost_amount=None):
    q, t = date.fromisoformat(quote_date), date.fromisoformat(today)
    age = (t-q).days; expired_days = max(0, age-validity_days)
    months_expired = expired_days/30
    revised = round(quoted_amount*(1+escalation_pct_per_month/100)**months_expired,2)
    result = {"age_days":age,"valid":expired_days == 0,"expired_days":expired_days,
              "quoted_amount":quoted_amount,"revised_amount":revised}
    if cost_amount is not None:
        result["margin_pct_at_revised"] = round((revised-cost_amount)/revised*100,2) if revised else 0.0
    return result
