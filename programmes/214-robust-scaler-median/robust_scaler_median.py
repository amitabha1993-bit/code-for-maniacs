"""Robust scaling. Stdlib only."""
import statistics
def _pct(s,p):
    idx=p*(len(s)-1); lo=int(idx); f=idx-lo
    return s[lo]*(1-f)+s[min(lo+1,len(s)-1)]*f
def robust_scale(values):
    if len(values)<2: raise ValueError("need at least 2 values")
    nums=[float(v) for v in values]; s=sorted(nums)
    med=statistics.median(nums); iqr=_pct(s,0.75)-_pct(s,0.25)
    if iqr==0: return {"scaled":[0.0]*len(nums),"median":med,"iqr":0.0}
    return {"scaled":[(v-med)/iqr for v in nums],"median":med,"iqr":iqr}
if __name__=="__main__":
    print(robust_scale([1,2,3,4,100]))
