"""350 TDS Late Deposit Interest Calculator.

Illustrative interest: 1%/month for delay in deduction and 1.5%/month for delay in deposit after deduction.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def tds_late_interest(tds_amount, months_deduction_delay=0, months_deposit_delay=0):
    if tds_amount < 0 or months_deduction_delay < 0 or months_deposit_delay < 0:
        raise ValueError("values >= 0")
    a = round(tds_amount * 0.01 * months_deduction_delay, 2)
    b = round(tds_amount * 0.015 * months_deposit_delay, 2)
    return {"tds": tds_amount, "deduction_delay_interest": a, "deposit_delay_interest": b,
            "total_payable": round(tds_amount + a + b, 2)}
