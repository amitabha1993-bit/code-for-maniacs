"""405 Price Elasticity Estimator.

Arc price elasticity of demand from two price/quantity points, classified elastic/inelastic, with revenue direction.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def price_elasticity(old_price, old_qty, new_price, new_qty):
    if min(old_price, old_qty, new_price, new_qty) <= 0: raise ValueError("values > 0")
    pct_price = (new_price-old_price)/((new_price+old_price)/2)
    pct_qty = (new_qty-old_qty)/((new_qty+old_qty)/2)
    elasticity = pct_qty/pct_price if pct_price else 0.0
    return {"elasticity":round(elasticity,3),
            "classification":"elastic" if abs(elasticity) > 1 else "inelastic" if abs(elasticity) < 1 else "unit_elastic",
            "old_revenue":round(old_price*old_qty,2),"new_revenue":round(new_price*new_qty,2)}
