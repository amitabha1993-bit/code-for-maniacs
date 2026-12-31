"""Spearman correlation. Stdlib only."""
import math, statistics
def _ranks(values):
    order=sorted(range(len(values)),key=lambda i:values[i]); ranks=[0.0]*len(values); i=0
    while i<len(order):
        j=i
        while j+1<len(order) and values[order[j+1]]==values[order[i]]: j+=1
        avg=(i+j)/2+1
        for k in range(i,j+1): ranks[order[k]]=avg
        i=j+1
    return ranks
def spearman(x,y):
    if len(x)!=len(y) or len(x)<2: raise ValueError("equal length >= 2 required")
    rx,ry=_ranks([float(v) for v in x]),_ranks([float(v) for v in y])
    mx,my=statistics.mean(rx),statistics.mean(ry)
    den=math.sqrt(sum((a-mx)**2 for a in rx)*sum((b-my)**2 for b in ry))
    if den==0: raise ValueError("zero variance in ranks")
    return {"rho":round(sum((a-mx)*(b-my) for a,b in zip(rx,ry))/den,6),
            "x_ranks":rx,"y_ranks":ry}
if __name__=="__main__":
    print(spearman([10,20,20,40],[1,2,3,4]))
