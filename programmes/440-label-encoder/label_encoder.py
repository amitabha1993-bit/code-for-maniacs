"""Encode categorical labels as integers in sorted class order."""
class LabelEncoder:
    def fit(self,labels):
        self.classes_=sorted(set(labels),key=str)
        self._index={c:i for i,c in enumerate(self.classes_)}; return self
    def transform(self,labels):
        out=[]
        for l in labels:
            if l not in self._index: raise ValueError(f"unseen label {l!r}")
            out.append(self._index[l])
        return out
    def fit_transform(self,labels): return self.fit(labels).transform(labels)
    def inverse_transform(self,codes): return [self.classes_[c] for c in codes]
if __name__=="__main__":
    e=LabelEncoder(); print(e.fit_transform(["cat","dog","cat"]),e.classes_)
