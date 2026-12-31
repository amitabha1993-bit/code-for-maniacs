"""Skewness and kurtosis. Stdlib only."""
import statistics
def shape(values):
    if len(values)<3: raise ValueError("need at least 3 values")
    nums=[float(v) for v in values]; mean=statistics.mean(nums); sd=statistics.pstdev(nums)
    if sd==0: return {"mean":mean,"stdev":0.0,"skewness":0.0,"excess_kurtosis":0.0,"shape":"constant"}
    skew=sum(((v-mean)/sd)**3 for v in nums)/len(nums)
    kurt=sum(((v-mean)/sd)**4 for v in nums)/len(nums)-3
    label="right-skewed" if skew>0.5 else ("left-skewed" if skew<-0.5 else "roughly symmetric")
    return {"mean":mean,"stdev":sd,"skewness":round(skew,6),
            "excess_kurtosis":round(kurt,6),"shape":label}
if __name__=="__main__":
    print(shape([1,1,1,2,3,10]))
