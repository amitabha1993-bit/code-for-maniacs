"""One-level decision tree choosing the split with maximum Gini gain."""
from collections import Counter
def _gini(labels):
    if not labels: return 0.0
    n=len(labels); return 1-sum((c/n)**2 for c in Counter(labels).values())
def _majority(labels): return Counter(labels).most_common(1)[0][0]
class DecisionStump:
    def fit(self, X, y):
        best=(-1,None,None); base=_gini(y); n=len(y)
        for j in range(len(X[0])):
            vals=sorted(set(r[j] for r in X))
            for a,b in zip(vals,vals[1:]):
                thr=(a+b)/2
                left=[y[i] for i in range(n) if X[i][j]<=thr]
                right=[y[i] for i in range(n) if X[i][j]>thr]
                gain=base-(len(left)*_gini(left)+len(right)*_gini(right))/n
                if gain>best[0]: best=(gain,j,thr)
        self.gain_,self.feature_,self.threshold_=best
        if self.feature_ is None:
            self.left_=self.right_=_majority(y)
        else:
            self.left_=_majority([y[i] for i in range(n) if X[i][self.feature_]<=self.threshold_])
            self.right_=_majority([y[i] for i in range(n) if X[i][self.feature_]>self.threshold_])
        return self
    def predict(self, X):
        if self.feature_ is None: return [self.left_]*len(X)
        return [self.left_ if r[self.feature_]<=self.threshold_ else self.right_ for r in X]
if __name__=="__main__":
    print(DecisionStump().fit([[1],[2],[9],[10]],[0,0,1,1]).predict([[1],[9]]))
