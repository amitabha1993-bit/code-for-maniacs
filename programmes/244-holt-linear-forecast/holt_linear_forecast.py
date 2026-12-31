"""Holt linear trend smoothing. Stdlib only."""
def forecast(values,alpha=0.5,beta=0.3,horizon=1):
    if len(values)<2: raise ValueError("need at least 2 values")
    if not (0<alpha<=1 and 0<=beta<=1): raise ValueError("alpha/beta out of range")
    if horizon<1: raise ValueError("horizon >= 1")
    nums=[float(v) for v in values]
    level,trend=nums[0],nums[1]-nums[0]
    for v in nums[1:]:
        prev=level
        level=alpha*v+(1-alpha)*(level+trend)
        trend=beta*(level-prev)+(1-beta)*trend
    return {"level":level,"trend":trend,
            "forecast":[level+(i+1)*trend for i in range(horizon)]}
if __name__=="__main__":
    print(forecast([10,12,14,16],0.8,0.5,2))
