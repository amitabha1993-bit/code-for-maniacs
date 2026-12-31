"""One-hot encoding for list-of-dicts categorical rows."""
class OneHotEncoder:
    def __init__(self,handle_unknown="ignore"): self.handle_unknown=handle_unknown
    def fit(self,rows):
        self.columns_=list(rows[0].keys()); self.categories_={}
        for c in self.columns_:
            self.categories_[c]=sorted({str(r[c]) for r in rows})
        self.feature_names_=[f"{c}={v}" for c in self.columns_ for v in self.categories_[c]]
        return self
    def transform(self,rows):
        out=[]
        for r in rows:
            vec=[]
            for c in self.columns_:
                cats=self.categories_[c]; val=str(r.get(c))
                if val not in cats and self.handle_unknown=="error":
                    raise ValueError(f"unknown category {val} for {c}")
                vec.extend(1 if val==cat else 0 for cat in cats)
            out.append(vec)
        return out
    def fit_transform(self,rows): return self.fit(rows).transform(rows)
if __name__=="__main__":
    e=OneHotEncoder(); print(e.fit_transform([{"city":"Kolkata","plan":"free"},{"city":"Delhi","plan":"pro"}]),e.feature_names_)
