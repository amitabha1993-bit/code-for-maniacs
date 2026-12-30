"""Monthly energy cost and saving from efficiency upgrade."""
def audit(load_kw,hours_day,rate_per_unit,saving_pct=20,days=30):
    units=load_kw*hours_day*days; cost=units*rate_per_unit
    return {"units":round(units),"monthly_cost":round(cost,2),
            "monthly_saving":round(cost*saving_pct/100,2),
            "yearly_saving":round(cost*saving_pct/100*12,2)}
