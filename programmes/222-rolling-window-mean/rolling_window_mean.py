"""Rolling mean. Stdlib only."""
def rolling_mean(values,window=3,min_periods=None):
    if window<1: raise ValueError("window >= 1")
    mp=window if min_periods is None else min_periods
    if not 1<=mp<=window: raise ValueError("bad min_periods")
    out=[]
    for i in range(len(values)):
        chunk=[float(v) for v in values[max(0,i-window+1):i+1]]
        out.append(sum(chunk)/len(chunk) if len(chunk)>=mp else None)
    return out
if __name__=="__main__":
    print(rolling_mean([1,2,3,4,5],3))
