"""418 Sales Funnel Analytics.

Stage-by-stage funnel conversion, overall lead-to-win rate, average deal size and probability-weighted pipeline value.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def funnel_analytics(stages, won_deals, won_revenue, open_pipeline=None):
    # stages: ordered list of (stage_name, count); open_pipeline: list of (value, win_probability_pct)
    if len(stages) < 2: raise ValueError("need at least 2 stages")
    conversions = []
    for (name_a, count_a), (name_b, count_b) in zip(stages, stages[1:]):
        conversions.append({"from":name_a,"to":name_b,
                            "conversion_pct":round(count_b/count_a*100,2) if count_a else 0.0})
    weighted = sum(v*p/100 for v, p in (open_pipeline or []))
    return {"stage_conversions":conversions,
            "overall_conversion_pct":round(stages[-1][1]/stages[0][1]*100,2) if stages[0][1] else 0.0,
            "average_deal_size":round(won_revenue/won_deals,2) if won_deals else 0.0,
            "weighted_pipeline":round(weighted,2)}
