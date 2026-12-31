"""K-means with k-means++ seeding and Lloyd iterations."""
import math, random
def _dist2(a,b): return sum((x-y)**2 for x,y in zip(a,b))
class KMeans:
    def __init__(self,k=3,seed=42,max_iter=100): self.k=k; self.seed=seed; self.max_iter=max_iter
    def fit(self,X):
        rng=random.Random(self.seed); cents=[list(X[rng.randrange(len(X))])]
        while len(cents)<self.k:
            weights=[min(_dist2(x,c) for c in cents) for x in X]; total=sum(weights)
            if total==0: cents.append(list(X[rng.randrange(len(X))])); continue
            r=rng.random()*total; acc=0
            for x,w in zip(X,weights):
                acc+=w
                if acc>=r: cents.append(list(x)); break
        labels=[0]*len(X)
        for _ in range(self.max_iter):
            new=[min(range(self.k),key=lambda c:_dist2(x,cents[c])) for x in X]
            if new==labels and _>0: labels=new; break
            labels=new
            for c in range(self.k):
                members=[X[i] for i in range(len(X)) if labels[i]==c]
                if members: cents[c]=[sum(m[j] for m in members)/len(members) for j in range(len(X[0]))]
        self.centroids_=cents; self.labels_=labels
        self.inertia_=sum(_dist2(X[i],cents[labels[i]]) for i in range(len(X)))
        return self
    def predict(self,X):
        return [min(range(self.k),key=lambda c:_dist2(x,self.centroids_[c])) for x in X]
if __name__=="__main__":
    print(KMeans(2).fit([[0,0],[0,1],[10,10],[10,11]]).labels_)
