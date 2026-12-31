"""K-nearest-neighbours regression, optional inverse-distance weighting."""
import math
class KNNRegressor:
    def __init__(self,k=3,weighted=True): self.k=k; self.weighted=weighted
    def fit(self,X,y): self.X_=[list(r) for r in X]; self.y_=list(y); return self
    def predict(self,X):
        out=[]
        for r in X:
            dists=sorted((math.sqrt(sum((a-b)**2 for a,b in zip(r,x))),self.y_[i]) for i,x in enumerate(self.X_))
            near=dists[:self.k]
            if any(d==0 for d,_ in near):
                out.append(next(v for d,v in near if d==0))
            elif self.weighted:
                out.append(sum(v/d for d,v in near)/sum(1/d for d,_ in near))
            else:
                out.append(sum(v for _,v in near)/len(near))
        return out
if __name__=="__main__":
    print(KNNRegressor(1).fit([[0],[10]],[0,100]).predict([[1],[9]]))
