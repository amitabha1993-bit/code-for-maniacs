"""Variance and standard deviation. Stdlib only."""
import statistics, math
def analyse(values):
    if len(values)<2: raise ValueError("need at least 2 values")
    nums=[float(v) for v in values]; mean=statistics.mean(nums)
    pvar=statistics.pvariance(nums); svar=statistics.variance(nums)
    return {"mean":mean,"population_variance":pvar,"sample_variance":svar,
      "population_stdev":math.sqrt(pvar),"sample_stdev":math.sqrt(svar),
      "coefficient_of_variation":round(math.sqrt(pvar)/mean,4) if mean else None}
if __name__=="__main__":
    print(analyse([2,4,6,8]))
