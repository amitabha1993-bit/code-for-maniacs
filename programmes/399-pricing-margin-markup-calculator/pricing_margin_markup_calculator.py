"""399 Margin vs Markup Pricing Calculator.

Converts between cost, selling price, markup % (on cost) and margin % (on price) — the classic pricing confusion, resolved.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def price_from_markup(cost, markup_pct):
    price = cost*(1+markup_pct/100)
    return {"cost":cost,"price":round(price,2),"markup_pct":markup_pct,
            "margin_pct":round((price-cost)/price*100,2) if price else 0.0}
def price_from_margin(cost, margin_pct):
    if margin_pct >= 100: raise ValueError("margin must be < 100%")
    price = cost/(1-margin_pct/100)
    return {"cost":cost,"price":round(price,2),"margin_pct":margin_pct,
            "markup_pct":round((price-cost)/cost*100,2) if cost else 0.0}
