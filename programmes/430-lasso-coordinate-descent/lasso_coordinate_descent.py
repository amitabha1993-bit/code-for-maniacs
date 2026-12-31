"""Lasso via cyclic coordinate descent with soft-threshold operator."""
def _soft(z,g): return max(z-g,0.0) if z>0 else min(z+g,0.0)
class LassoRegression:
    def __init__(self,alpha=0.1,iters=500): self.alpha=alpha; self.iters=iters
    def fit(self,X,y):
        n,d=len(X),len(X[0])
        self.x_mean_=[sum(r[j] for r in X)/n for j in range(d)]; self.y_mean_=sum(y)/n
        Z=[[r[j]-self.x_mean_[j] for j in range(d)] for r in X]; yc=[v-self.y_mean_ for v in y]
        w=[0.0]*d; col_norm=[sum(Z[i][j]**2 for i in range(n))/n for j in range(d)]
        for _ in range(self.iters):
            for j in range(d):
                if col_norm[j]==0: continue
                rho=sum(Z[i][j]*(yc[i]-sum(w[k]*Z[i][k] for k in range(d) if k!=j)) for i in range(n))/n
                w[j]=_soft(rho,self.alpha)/col_norm[j]
        self.coef_=w; return self
    def predict(self,X):
        return [self.y_mean_+sum(self.coef_[j]*(r[j]-self.x_mean_[j]) for j in range(len(r))) for r in X]
if __name__=="__main__":
    X=[[float(i),float(i%2)] for i in range(20)]; y=[3*i for i in range(20)]
    print(LassoRegression(0.01).fit(X,y).coef_)
