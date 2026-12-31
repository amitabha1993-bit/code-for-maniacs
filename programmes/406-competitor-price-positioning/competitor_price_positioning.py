"""406 Competitor Price Positioning.

Positions your price against competitor prices: rank, percentile, premium/discount vs median, and a positioning label.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
import statistics
def price_positioning(my_price, competitor_prices):
    if not competitor_prices: raise ValueError("need competitor prices")
    median = statistics.median(competitor_prices)
    cheaper_than = sum(1 for p in competitor_prices if my_price < p)
    vs_median = round((my_price/median-1)*100,2) if median else 0.0
    label = "budget" if vs_median < -10 else "premium" if vs_median > 10 else "mid-market"
    return {"my_price":my_price,"competitor_median":median,
            "competitor_min":min(competitor_prices),"competitor_max":max(competitor_prices),
            "vs_median_pct":vs_median,"cheaper_than_count":cheaper_than,"positioning":label}
