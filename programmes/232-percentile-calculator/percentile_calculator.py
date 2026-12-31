"""Percentile calculation. Stdlib only."""
def percentile(values,p):
    if not values: raise ValueError("values required")
    if not 0<=p<=100: raise ValueError("p in 0..100")
    s=sorted(float(v) for v in values)
    if len(s)==1: return s[0]
    idx=p/100*(len(s)-1); lo=int(idx); f=idx-lo
    return s[lo]*(1-f)+s[min(lo+1,len(s)-1)]*f
def percentiles(values,ps=(10,25,50,75,90)):
    return {p:percentile(values,p) for p in ps}
if __name__=="__main__":
    print(percentiles(list(range(1,101))))
