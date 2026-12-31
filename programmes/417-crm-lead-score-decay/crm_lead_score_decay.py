"""417 CRM Lead Score with Recency Decay.

Lead score from fit + engagement signals, decayed by days since last activity (half-life model), banded hot/warm/cold.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def lead_score(fit_points, engagement_points, days_since_activity, half_life_days=30):
    if fit_points < 0 or engagement_points < 0 or days_since_activity < 0:
        raise ValueError("values >= 0")
    raw = fit_points+engagement_points
    decayed = raw*(0.5**(days_since_activity/half_life_days))
    band = "hot" if decayed >= 70 else "warm" if decayed >= 40 else "cold"
    return {"raw_score":raw,"decayed_score":round(decayed,2),"band":band,
            "follow_up_within_days":{"hot":1,"warm":3,"cold":14}[band]}
