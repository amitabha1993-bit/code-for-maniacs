"""Linear SVM trained by subgradient descent on hinge loss + L2 penalty."""
import random
class LinearSVM:
    def __init__(self,C=1.0,epochs=200,lr=0.05,seed=42):
        self.C=C; self.epochs=epochs; self.lr=lr; self.seed=seed
    def fit(self,X,y):
        labels=[1 if v==1 else -1 for v in y]; d=len(X[0]); w=[0.0]*d; b=0.0
        rng=random.Random(self.seed); idx=list(range(len(X)))
        for epoch in range(self.epochs):
            rng.shuffle(idx); eta=self.lr/(1+epoch*0.05)
            for i in idx:
                r,yi=X[i],labels[i]; margin=yi*(sum(wj*xj for wj,xj in zip(w,r))+b)
                for j in range(d):
                    grad=w[j]-(self.C*yi*r[j] if margin<1 else 0.0)
                    w[j]-=eta*grad
                if margin<1: b+=eta*self.C*yi
        self.w_,self.b_=w,b; return self
    def decision_function(self,X):
        return [sum(wj*xj for wj,xj in zip(self.w_,r))+self.b_ for r in X]
    def predict(self,X): return [1 if s>=0 else -1 for s in self.decision_function(X)]
if __name__=="__main__":
    print(LinearSVM().fit([[0],[1],[9],[10]],[-1,-1,1,1]).predict([[0],[10]]))
