"""358 Capital Gains Holding Period Classifier.

Classifies a holding as short/long term from buy/sell dates using illustrative thresholds per asset class, and reports holding days.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
from datetime import date
THRESHOLDS = {"equity":12, "property":24, "gold":24, "debt":24, "other":36}  # months, illustrative
def classify_holding(asset_type, buy_date, sell_date):
    if asset_type not in THRESHOLDS: raise ValueError("unknown asset_type")
    b, s = date.fromisoformat(buy_date), date.fromisoformat(sell_date)
    if s < b: raise ValueError("sell before buy")
    months = (s.year-b.year)*12 + (s.month-b.month) + (1 if s.day > b.day else 0)
    return {"asset_type":asset_type,"holding_days":(s-b).days,"approx_months":months,
            "classification":"long_term" if months > THRESHOLDS[asset_type] else "short_term"}
