"""Isolation forest: anomalies isolate in fewer random splits."""
import math, random
class _Node:
    __slots__=("feature","split","left","right","size")
    def __init__(self,size):
        self.size=size; self.feature=None; self.split=None
        self.left=None; self.right=None
def _c(n):
    if n<=1: return 0.0
    return 2*(math.log(n-1)+0.5772156649)-2*(n-1)/n
class IsolationForestLite:
    def __init__(self,n_trees=50,sample_size=64,seed=42):
        self.n_trees=n_trees; self.sample_size=sample_size; self.seed=seed
    def _build(self,X,depth,rng):
        node=_Node(len(X))
        if len(X)<=1 or depth>=math.ceil(math.log2(max(2,self.sample_size))):
            return node
        d=len(X[0]); features=list(range(d)); rng.shuffle(features)
        for j in features:
            lo=min(r[j] for r in X); hi=max(r[j] for r in X)
            if lo<hi:
                node.feature=j; node.split=rng.uniform(lo,hi)
                left=[r for r in X if r[j]<node.split]
                right=[r for r in X if r[j]>=node.split]
                if left and right:
                    node.left=self._build(left,depth+1,rng)
                    node.right=self._build(right,depth+1,rng)
                    return node
        return node
    def fit(self,X):
        rng=random.Random(self.seed)
        self.sample_=min(self.sample_size,len(X)); self.trees_=[]
        for _ in range(self.n_trees):
            sample=rng.sample(X,self.sample_) if len(X)>self.sample_ else list(X)
            self.trees_.append(self._build(sample,0,rng))
        return self
    def _path(self,node,x,depth=0):
        if node.feature is None: return depth+_c(node.size)
        nxt=node.left if x[node.feature]<node.split else node.right
        return self._path(nxt,x,depth+1)
    def score_samples(self,X):
        denom=_c(self.sample_) or 1.0
        return [2**(-(sum(self._path(t,x) for t in self.trees_)/len(self.trees_))/denom)
                for x in X]
    def predict(self,X,threshold=0.6):
        return [-1 if s>threshold else 1 for s in self.score_samples(X)]
if __name__=="__main__":
    X=[[float(i%5),float(i%3)] for i in range(40)]+[[100.0,100.0]]
    print(IsolationForestLite(seed=1).fit(X).score_samples([[2,1],[100,100]]))
