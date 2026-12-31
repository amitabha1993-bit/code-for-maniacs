"""Bagging over decision stumps with random feature subsets (mini random forest)."""
import random
from collections import Counter
def _gini(labels):
    if not labels: return 0.0
    n=len(labels); return 1-sum((c/n)**2 for c in Counter(labels).values())
class _Stump:
    def fit(self,X,y,features):
        best=(-1,None,None); base=_gini(y); n=len(y)
        for j in features:
            vals=sorted(set(r[j] for r in X))
            for a,b in zip(vals,vals[1:]):
                thr=(a+b)/2
                L=[y[i] for i in range(n) if X[i][j]<=thr]; R=[y[i] for i in range(n) if X[i][j]>thr]
                gain=base-(len(L)*_gini(L)+len(R)*_gini(R))/n
                if gain>best[0]: best=(gain,j,thr)
        _,self.j,self.thr=best
        if self.j is None: self.left=self.right=Counter(y).most_common(1)[0][0]
        else:
            self.left=Counter(y[i] for i in range(n) if X[i][self.j]<=self.thr).most_common(1)[0][0]
            self.right=Counter(y[i] for i in range(n) if X[i][self.j]>self.thr).most_common(1)[0][0]
        return self
    def predict_one(self,r):
        return self.left if self.j is None or r[self.j]<=self.thr else self.right
class BaggedStumps:
    def __init__(self,n_estimators=25,seed=42): self.n=n_estimators; self.seed=seed
    def fit(self,X,y):
        rng=random.Random(self.seed); d=len(X[0]); k=max(1,int(d**0.5)); self.trees_=[]
        for _ in range(self.n):
            idx=[rng.randrange(len(X)) for _ in range(len(X))]
            feats=rng.sample(range(d),k)
            self.trees_.append(_Stump().fit([X[i] for i in idx],[y[i] for i in idx],feats))
        return self
    def predict(self,X):
        return [Counter(t.predict_one(r) for t in self.trees_).most_common(1)[0][0] for r in X]
if __name__=="__main__":
    X=[[i,i%3] for i in range(20)]; y=[0]*10+[1]*10
    print(BaggedStumps().fit(X,y).predict([[1,0],[19,1]]))
