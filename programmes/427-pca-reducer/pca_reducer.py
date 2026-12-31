"""Principal component analysis via covariance power iteration."""
import math, random
class PCA:
    def __init__(self,n_components=2): self.n=n_components
    def fit(self,X):
        n,d=len(X),len(X[0]); self.mean_=[sum(r[j] for r in X)/n for j in range(d)]
        Z=[[r[j]-self.mean_[j] for j in range(d)] for r in X]
        cov=[[sum(Z[i][a]*Z[i][b] for i in range(n))/(n-1) for b in range(d)] for a in range(d)]
        total=sum(cov[j][j] for j in range(d)) or 1.0
        self.components_=[]; self.explained_variance_ratio_=[]
        rng=random.Random(0)
        for _ in range(min(self.n,d)):
            v=[rng.uniform(-1,1) for _ in range(d)]
            for _ in range(200):
                w=[sum(cov[a][b]*v[b] for b in range(d)) for a in range(d)]
                norm=math.sqrt(sum(x*x for x in w))
                if norm<1e-12: break
                v=[x/norm for x in w]
            lam=sum(v[a]*sum(cov[a][b]*v[b] for b in range(d)) for a in range(d))
            self.components_.append(v); self.explained_variance_ratio_.append(max(lam,0)/total)
            for a in range(d):
                for b in range(d): cov[a][b]-=lam*v[a]*v[b]
        return self
    def transform(self,X):
        return [[sum((r[j]-self.mean_[j])*comp[j] for j in range(len(r))) for comp in self.components_] for r in X]
    def fit_transform(self,X): return self.fit(X).transform(X)
if __name__=="__main__":
    p=PCA(1); print(p.fit_transform([[1,2],[2,4],[3,6],[4,8]]), p.explained_variance_ratio_)
