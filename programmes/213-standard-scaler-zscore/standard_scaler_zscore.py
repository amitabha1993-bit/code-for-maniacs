"""Standard (z-score) scaling. Stdlib only."""
import statistics
def standard_scale(values):
    if len(values)<2: raise ValueError("need at least 2 values")
    nums=[float(v) for v in values]; mean=statistics.mean(nums); sd=statistics.pstdev(nums)
    if sd==0: return {"scaled":[0.0]*len(nums),"mean":mean,"stdev":0.0}
    return {"scaled":[(v-mean)/sd for v in nums],"mean":mean,"stdev":sd}
if __name__=="__main__":
    print(standard_scale([2,4,6]))
