"""Exponential smoothing. Stdlib only."""
def forecast(values,alpha=0.3,horizon=1):
    if not values: raise ValueError("values required")
    if not 0<alpha<=1: raise ValueError("alpha in (0,1]")
    if horizon<1: raise ValueError("horizon >= 1")
    level=float(values[0]); fitted=[level]
    for v in values[1:]:
        level=alpha*float(v)+(1-alpha)*level; fitted.append(level)
    return {"level":level,"forecast":[level]*horizon,"fitted":fitted}
if __name__=="__main__":
    print(forecast([10,12,14],0.5,2))
