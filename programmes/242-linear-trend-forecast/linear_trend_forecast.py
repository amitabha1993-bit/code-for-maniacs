"""Linear trend forecast. Stdlib only."""
import statistics
def forecast(values,horizon=1):
    if len(values)<2: raise ValueError("need at least 2 values")
    if horizon<1: raise ValueError("horizon >= 1")
    ys=[float(v) for v in values]; xs=list(range(len(ys)))
    mx,my=statistics.mean(xs),statistics.mean(ys)
    den=sum((x-mx)**2 for x in xs)
    slope=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/den
    intercept=my-slope*mx
    return {"slope":slope,"intercept":intercept,
            "forecast":[intercept+slope*(len(ys)+i) for i in range(horizon)]}
if __name__=="__main__":
    print(forecast([10,12,14,16],2))
