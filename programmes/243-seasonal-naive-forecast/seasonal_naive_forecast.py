"""Seasonal naive forecast. Stdlib only."""
def forecast(values,period=7,horizon=7):
    if period<1 or horizon<1: raise ValueError("period/horizon >= 1")
    if len(values)<period: raise ValueError("history shorter than one season")
    season=[float(v) for v in values[-period:]]
    return {"season":season,"forecast":[season[i%period] for i in range(horizon)]}
if __name__=="__main__":
    print(forecast([1,2,3,4,5,6,7,8],4,6))
