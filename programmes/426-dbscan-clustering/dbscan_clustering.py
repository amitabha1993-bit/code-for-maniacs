"""DBSCAN density clustering: core, border and noise points."""
import math
def _d(a,b): return math.sqrt(sum((x-y)**2 for x,y in zip(a,b)))
def dbscan(X, eps=1.5, min_samples=3):
    n=len(X); neighbours=[[j for j in range(n) if _d(X[i],X[j])<=eps] for i in range(n)]
    labels=[None]*n; cluster=0
    for i in range(n):
        if labels[i] is not None: continue
        if len(neighbours[i])<min_samples: labels[i]=-1; continue
        labels[i]=cluster; queue=list(neighbours[i])
        while queue:
            j=queue.pop()
            if labels[j]==-1: labels[j]=cluster
            if labels[j] is not None: continue
            labels[j]=cluster
            if len(neighbours[j])>=min_samples:
                queue.extend(m for m in neighbours[j] if labels[m] is None or labels[m]==-1)
        cluster+=1
    return labels
if __name__=="__main__": print(dbscan([[0,0],[0,1],[1,0],[50,50]],eps=2,min_samples=2))
