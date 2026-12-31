"""Pearson correlation. Stdlib only."""
import math, statistics
def pearson(x,y):
    if len(x)!=len(y) or len(x)<2: raise ValueError("equal length >= 2 required")
    xs=[float(v) for v in x]; ys=[float(v) for v in y]
    mx,my=statistics.mean(xs),statistics.mean(ys)
    num=sum((a-mx)*(b-my) for a,b in zip(xs,ys))
    den=math.sqrt(sum((a-mx)**2 for a in xs)*sum((b-my)**2 for b in ys))
    if den==0: raise ValueError("zero variance in input")
    r=num/den
    strength="strong" if abs(r)>=0.7 else ("moderate" if abs(r)>=0.4 else "weak")
    return {"r":round(r,6),"strength":strength,"direction":"positive" if r>0 else ("negative" if r<0 else "none")}
if __name__=="__main__":
    print(pearson([1,2,3,4],[2,4,6,8]))
