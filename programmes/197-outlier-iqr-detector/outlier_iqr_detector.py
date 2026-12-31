"""IQR outlier detection. Stdlib only."""
def _pct(sorted_vals,p):
    if len(sorted_vals)==1: return float(sorted_vals[0])
    idx=p*(len(sorted_vals)-1); lo=int(idx); frac=idx-lo
    return sorted_vals[lo]*(1-frac)+sorted_vals[min(lo+1,len(sorted_vals)-1)]*frac
def iqr_outliers(values,k=1.5):
    if len(values)<4: raise ValueError("need at least 4 values")
    if k<=0: raise ValueError("k must be positive")
    s=sorted(float(v) for v in values); q1,q3=_pct(s,0.25),_pct(s,0.75); iqr=q3-q1
    lo,hi=q1-k*iqr,q3+k*iqr
    idx=[i for i,v in enumerate(values) if float(v)<lo or float(v)>hi]
    return {"q1":q1,"q3":q3,"iqr":iqr,"lower":lo,"upper":hi,
            "outlier_indices":idx,"outliers":[values[i] for i in idx]}
if __name__=="__main__":
    print(iqr_outliers([10,11,12,11,10,12,100]))
