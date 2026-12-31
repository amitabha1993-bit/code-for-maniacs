"""Binary logistic regression, batch gradient descent, feature standardisation."""
import math
class LogisticRegression:
    def __init__(self, lr=0.5, epochs=500, l2=0.001):
        self.lr=lr; self.epochs=epochs; self.l2=l2
    @staticmethod
    def _sig(z): return 1/(1+math.exp(-max(-35,min(35,z))))
    def fit(self, X, y):
        n,d=len(X),len(X[0])
        self.mu_=[sum(r[j] for r in X)/n for j in range(d)]
        self.sd_=[(sum((r[j]-self.mu_[j])**2 for r in X)/n)**0.5 or 1.0 for j in range(d)]
        Z=[[(r[j]-self.mu_[j])/self.sd_[j] for j in range(d)] for r in X]
        w=[0.0]*d; b=0.0
        for _ in range(self.epochs):
            gw=[0.0]*d; gb=0.0
            for zi,yi in zip(Z,y):
                e=self._sig(sum(wj*zj for wj,zj in zip(w,zi))+b)-yi
                for j in range(d): gw[j]+=e*zi[j]
                gb+=e
            for j in range(d): w[j]-=self.lr*(gw[j]/n+self.l2*w[j])
            b-=self.lr*gb/n
        self.w_,self.b_=w,b; return self
    def predict_proba(self, X):
        return [self._sig(sum(self.w_[j]*(r[j]-self.mu_[j])/self.sd_[j] for j in range(len(r)))+self.b_) for r in X]
    def predict(self, X): return [1 if p>=0.5 else 0 for p in self.predict_proba(X)]
if __name__=="__main__":
    m=LogisticRegression().fit([[0],[1],[2],[8],[9],[10]],[0,0,0,1,1,1]); print(m.predict([[1],[9]]))
