"""Quantile binning. Stdlib only."""
def quantile_bins(values,n_bins=4):
    if len(values)<n_bins: raise ValueError("need at least n_bins values")
    s=sorted(float(v) for v in values); edges=[]
    for i in range(n_bins+1):
        idx=i*(len(s)-1)/n_bins; lo=int(idx); frac=idx-lo
        edges.append(s[lo]*(1-frac)+s[min(lo+1,len(s)-1)]*frac)
    edges=sorted(set(edges))
    if len(edges)<2: return {"edges":edges,"assignments":[0]*len(values),"counts":[len(values)]}
    def assign(v):
        for i in range(len(edges)-1):
            if float(v)<=edges[i+1] or i==len(edges)-2: return i
    a=[assign(v) for v in values]
    return {"edges":edges,"assignments":a,"counts":[a.count(i) for i in range(len(edges)-1)]}
if __name__=="__main__":
    print(quantile_bins(list(range(1,101)),4))
