"""Label encoding. Stdlib only."""
class LabelEncoder:
    def fit(self,values):
        self.classes_=sorted({str(v) for v in values})
        self._map={c:i for i,c in enumerate(self.classes_)}; return self
    def transform(self,values,unknown=-1):
        if not hasattr(self,"classes_"): raise ValueError("not fitted")
        return [self._map.get(str(v),unknown) for v in values]
    def inverse(self,labels):
        return [self.classes_[i] if 0<=i<len(self.classes_) else None for i in labels]
    def fit_transform(self,values): return self.fit(values).transform(values)
if __name__=="__main__":
    e=LabelEncoder(); print(e.fit_transform(["b","a","b"]), e.classes_)
