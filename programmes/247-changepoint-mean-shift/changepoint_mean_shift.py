"""Mean-shift changepoint detection. Stdlib only."""
import statistics
def changepoint(values,min_segment=2):
    if min_segment<1: raise ValueError("min_segment >= 1")
    if len(values)<2*min_segment: raise ValueError("series too short")
    nums=[float(v) for v in values]; best=None
    for split in range(min_segment,len(nums)-min_segment+1):
        left,right=nums[:split],nums[split:]
        ml,mr=statistics.mean(left),statistics.mean(right)
        sse=sum((v-ml)**2 for v in left)+sum((v-mr)**2 for v in right)
        if best is None or sse<best["sse"]:
            best={"index":split,"mean_before":ml,"mean_after":mr,
                  "shift":mr-ml,"sse":sse}
    return best
if __name__=="__main__":
    print(changepoint([10,10,11,10,30,31,30,29]))
