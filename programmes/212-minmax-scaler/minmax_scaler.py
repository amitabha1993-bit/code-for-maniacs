"""Min-max scaling. Stdlib only."""
def minmax_scale(values,feature_range=(0.0,1.0)):
    if not values: raise ValueError("values required")
    lo_r,hi_r=feature_range
    if hi_r<=lo_r: raise ValueError("bad feature_range")
    lo,hi=float(min(values)),float(max(values))
    if lo==hi: return [float(lo_r)]*len(values)
    return [lo_r+(float(v)-lo)/(hi-lo)*(hi_r-lo_r) for v in values]
def minmax_inverse(scaled,original_min,original_max,feature_range=(0.0,1.0)):
    lo_r,hi_r=feature_range
    return [original_min+(v-lo_r)/(hi_r-lo_r)*(original_max-original_min) for v in scaled]
if __name__=="__main__":
    print(minmax_scale([10,20,30]))
