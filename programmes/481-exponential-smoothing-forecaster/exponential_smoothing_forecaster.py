"""Holt-Winters triple exponential smoothing (additive)."""
def holt_winters(series,season_length=4,steps=4,alpha=0.4,beta=0.2,gamma=0.3):
    if len(series)<2*season_length:
        raise ValueError("need at least two seasons of data")
    season=list(series[:season_length])
    level=sum(season)/season_length
    trend=(sum(series[season_length:2*season_length])/season_length-level)/season_length
    seasonal=[v-level for v in season]
    fitted=[]
    for i,v in enumerate(series):
        s=seasonal[i%season_length]
        fitted.append(level+trend+s)
        prev_level=level
        level=alpha*(v-s)+(1-alpha)*(level+trend)
        trend=beta*(level-prev_level)+(1-beta)*trend
        seasonal[i%season_length]=gamma*(v-level)+(1-gamma)*s
    forecasts=[level+(h+1)*trend+seasonal[(len(series)+h)%season_length]
               for h in range(steps)]
    return {"forecast":forecasts,"level":level,"trend":trend,
            "seasonal":seasonal,"fitted":fitted}
def simple_exponential_smoothing(series,alpha=0.3,steps=3):
    level=float(series[0])
    for v in series[1:]: level=alpha*v+(1-alpha)*level
    return [level]*steps
def fit_alpha(series):
    best=None
    for a10 in range(1,10):
        alpha=a10/10; level=float(series[0]); error=0.0
        for v in series[1:]:
            error+=(v-level)**2; level=alpha*v+(1-alpha)*level
        if best is None or error<best[1]: best=(alpha,error)
    return best[0]
if __name__=="__main__":
    data=[10,20,15,25]*4
    print(holt_winters(data,4,4)["forecast"])
