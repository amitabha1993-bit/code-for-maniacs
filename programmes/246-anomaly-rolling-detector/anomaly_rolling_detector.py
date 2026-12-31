"""Rolling anomaly detection. Stdlib only."""
import statistics
def detect(values,window=5,k=3.0):
    if window<2: raise ValueError("window >= 2")
    if k<=0: raise ValueError("k > 0")
    nums=[float(v) for v in values]; out=[]
    for i,v in enumerate(nums):
        prior=nums[max(0,i-window):i]
        if len(prior)<2: continue
        mean=statistics.mean(prior); sd=statistics.pstdev(prior)
        if (sd==0 and v!=mean) or (sd>0 and abs(v-mean)>k*sd):
            out.append({"index":i,"value":values[i],"prior_mean":mean,"prior_stdev":sd})
    return out
if __name__=="__main__":
    print(detect([10,11,10,11,10,50],5,2.0))
