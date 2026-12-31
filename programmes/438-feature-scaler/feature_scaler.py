"""Column scalers: standard (z-score), min-max and robust (median/IQR)."""
import statistics
class FeatureScaler:
    def __init__(self,method="standard"): self.method=method
    def fit(self,X):
        cols=list(zip(*X)); self.center_=[]; self.scale_=[]
        for col in cols:
            if self.method=="standard":
                mu=sum(col)/len(col); sd=(sum((v-mu)**2 for v in col)/len(col))**0.5
                self.center_.append(mu); self.scale_.append(sd or 1.0)
            elif self.method=="minmax":
                self.center_.append(min(col)); self.scale_.append((max(col)-min(col)) or 1.0)
            elif self.method=="robust":
                q=statistics.quantiles(col,n=4,method="inclusive")
                self.center_.append(statistics.median(col)); self.scale_.append((q[2]-q[0]) or 1.0)
            else: raise ValueError("unknown method")
        return self
    def transform(self,X):
        return [[(r[j]-self.center_[j])/self.scale_[j] for j in range(len(r))] for r in X]
    def inverse_transform(self,X):
        return [[r[j]*self.scale_[j]+self.center_[j] for j in range(len(r))] for r in X]
    def fit_transform(self,X): return self.fit(X).transform(X)
if __name__=="__main__": print(FeatureScaler("minmax").fit_transform([[0,10],[5,20],[10,30]]))
