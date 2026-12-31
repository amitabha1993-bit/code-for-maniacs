"""400 Stacked Discount Calculator.

Applies sequential percentage discounts correctly (multiplicatively, not additively) and reports the effective total discount.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def stacked_discount(price, discount_pcts):
    if price < 0 or any(d < 0 or d > 100 for d in discount_pcts): raise ValueError("check inputs")
    final = price
    steps = []
    for d in discount_pcts:
        final = round(final*(1-d/100),2); steps.append(final)
    return {"original":price,"steps":steps,"final_price":final,
            "effective_discount_pct":round((1-final/price)*100,2) if price else 0.0,
            "total_saved":round(price-final,2)}
