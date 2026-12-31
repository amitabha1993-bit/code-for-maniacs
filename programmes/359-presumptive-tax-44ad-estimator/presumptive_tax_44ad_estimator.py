"""359 Presumptive Taxation (44AD-style) Estimator.

Illustrative presumptive profit: 6% of digital receipts + 8% of cash receipts, with a Rs.2 crore turnover eligibility ceiling.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def presumptive_profit(digital_receipts, cash_receipts, ceiling=20000000):
    if digital_receipts < 0 or cash_receipts < 0: raise ValueError("receipts >= 0")
    turnover = digital_receipts + cash_receipts
    profit = round(digital_receipts*0.06 + cash_receipts*0.08, 2)  # illustrative
    return {"turnover":turnover,"presumptive_profit":profit,
            "profit_pct":round(profit/turnover*100,2) if turnover else 0.0,
            "eligible": turnover <= ceiling}
