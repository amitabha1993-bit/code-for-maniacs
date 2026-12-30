"""Simple lightning risk score for a building (estimation aid)."""
def risk(height_m,area_m2,thunder_days,occupancy="office"):
    score=height_m*0.5+area_m2/500+thunder_days*0.3
    score*=1.5 if occupancy in ("hospital","school") else 1
    level="high" if score>40 else ("medium" if score>20 else "low")
    return {"score":round(score,1),"level":level,"lps_needed":level!="low"}
