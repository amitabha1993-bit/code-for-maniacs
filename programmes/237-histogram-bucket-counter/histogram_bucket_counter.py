"""Histogram bucket counting. Stdlib only."""
import math
def histogram(values,bin_width=None,n_bins=10):
    if not values: raise ValueError("values required")
    nums=[float(v) for v in values]; lo,hi=min(nums),max(nums)
    if lo==hi: return {"bins":[{"start":lo,"end":hi,"count":len(nums)}]}
    width=float(bin_width) if bin_width else (hi-lo)/n_bins
    if width<=0: raise ValueError("bin_width > 0")
    count=int(math.ceil((hi-lo)/width))
    bins=[{"start":lo+i*width,"end":lo+(i+1)*width,"count":0} for i in range(count)]
    for v in nums:
        idx=min(int((v-lo)/width),count-1); bins[idx]["count"]+=1
    return {"bin_width":width,"bins":bins}
if __name__=="__main__":
    print(histogram([1,2,2,7,9],bin_width=3))
