"""Descriptive statistics. Stdlib only."""
import statistics
def _pct(s,p):
    idx=p*(len(s)-1); lo=int(idx); f=idx-lo
    return s[lo]*(1-f)+s[min(lo+1,len(s)-1)]*f
def describe(values):
    if not values: raise ValueError("values required")
    nums=[float(v) for v in values]; s=sorted(nums)
    return {"count":len(nums),"sum":sum(nums),"mean":statistics.mean(nums),
      "median":statistics.median(nums),"min":s[0],"max":s[-1],"range":s[-1]-s[0],
      "q1":_pct(s,0.25),"q3":_pct(s,0.75),
      "variance":statistics.pvariance(nums),"stdev":statistics.pstdev(nums)}
if __name__=="__main__":
    print(describe([2,4,4,6,8]))
