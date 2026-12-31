"""TF-IDF vectorizer: smoothed idf, L2-normalised rows."""
import math, re
from collections import Counter
def _tokens(text): return re.findall(r"[a-z0-9]+", text.lower())
class TfidfVectorizer:
    def __init__(self, min_df=1):
        self.min_df=min_df; self.vocabulary_={}; self.idf_=[]
    def fit(self, docs):
        docs=list(docs); df=Counter()
        for d in docs: df.update(set(_tokens(d)))
        terms=sorted(t for t,c in df.items() if c>=self.min_df)
        self.vocabulary_={t:i for i,t in enumerate(terms)}
        n=len(docs)
        self.idf_=[math.log((1+n)/(1+df[t]))+1.0 for t in terms]
        return self
    def transform(self, docs):
        rows=[]
        for d in docs:
            counts=Counter(t for t in _tokens(d) if t in self.vocabulary_)
            row=[0.0]*len(self.vocabulary_)
            for t,c in counts.items():
                i=self.vocabulary_[t]; row[i]=(1+math.log(c))*self.idf_[i]
            norm=math.sqrt(sum(v*v for v in row)) or 1.0
            rows.append([v/norm for v in row])
        return rows
    def fit_transform(self, docs):
        docs=list(docs); return self.fit(docs).transform(docs)
if __name__=="__main__":
    v=TfidfVectorizer(); print(v.fit_transform(["cat sat","dog sat"]), v.vocabulary_)
