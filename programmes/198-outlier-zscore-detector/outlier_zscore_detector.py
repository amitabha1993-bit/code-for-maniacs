"""Z-score outlier detection. Stdlib only."""
import statistics
def zscore_outliers(values,threshold=3.0):
    if len(values)<2: raise ValueError("need at least 2 values")
    if threshold<=0: raise ValueError("threshold must be positive")
    nums=[float(v) for v in values]; mean=statistics.mean(nums); sd=statistics.pstdev(nums)
    if sd==0: return {"mean":mean,"stdev":0.0,"outlier_indices":[],"outliers":[]}
    idx=[i for i,v in enumerate(nums) if abs((v-mean)/sd)>threshold]
    return {"mean":mean,"stdev":sd,"outlier_indices":idx,"outliers":[values[i] for i in idx]}
if __name__=="__main__":
    print(zscore_outliers([10]*20+[100],2.0))
