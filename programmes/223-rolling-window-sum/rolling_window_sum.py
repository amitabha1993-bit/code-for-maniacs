"""Rolling sum. Stdlib only."""
def rolling_sum(values,window=7):
    if window<1: raise ValueError("window >= 1")
    out=[]; total=0.0; nums=[float(v) for v in values]
    for i,v in enumerate(nums):
        total+=v
        if i>=window: total-=nums[i-window]
        out.append(total if i>=window-1 else None)
    return out
if __name__=="__main__":
    print(rolling_sum([10,20,30,40],3))
