"""391 Safety Stock Calculator.

Safety stock from demand variability, lead time and a service-level z-factor, plus the resulting reorder point.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
Z = {90:1.28, 95:1.65, 97.5:1.96, 99:2.33}
def safety_stock(avg_daily_demand, std_daily_demand, lead_time_days, service_level_pct=95):
    if service_level_pct not in Z: raise ValueError(f"service level must be one of {sorted(Z)}")
    ss = Z[service_level_pct]*std_daily_demand*(lead_time_days**0.5)
    return {"safety_stock":round(ss,2),
            "reorder_point":round(avg_daily_demand*lead_time_days+ss,2),
            "z_factor":Z[service_level_pct]}
