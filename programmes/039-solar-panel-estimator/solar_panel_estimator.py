"""Solar Panel Estimator - original, stdlib only."""
def panels_needed(daily_kwh,panel_w=550,sun_hours=5,efficiency=0.8):
    import math; return math.ceil(daily_kwh*1000/(panel_w*sun_hours*efficiency))
