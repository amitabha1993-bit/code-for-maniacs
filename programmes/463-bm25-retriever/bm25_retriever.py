"""Okapi BM25 lexical retrieval."""
import math, re
from collections import Counter
def _tok(t): return re.findall(r"[a-z0-9]+",t.lower())
class BM25Retriever:
    def __init__(self,k1=1.5,b=0.75): self.k1=k1; self.b=b
    def fit(self,docs):
        self.docs_=list(docs); self.tokens_=[_tok(d) for d in docs]
        self.avg_len_=sum(len(t) for t in self.tokens_)/max(1,len(docs))
        df=Counter()
        for toks in self.tokens_: df.update(set(toks))
        n=len(docs)
        self.idf_={t:math.log(1+(n-c+0.5)/(c+0.5)) for t,c in df.items()}
        self.tf_=[Counter(t) for t in self.tokens_]
        return self
    def score(self,query,doc_index):
        terms=_tok(query); tf=self.tf_[doc_index]; dl=len(self.tokens_[doc_index])
        total=0.0
        for t in terms:
            if t not in tf: continue
            denom=tf[t]+self.k1*(1-self.b+self.b*dl/self.avg_len_)
            total+=self.idf_.get(t,0)*(tf[t]*(self.k1+1))/denom
        return total
    def search(self,query,top_n=5):
        scored=[(i,self.score(query,i)) for i in range(len(self.docs_))]
        scored=[s for s in scored if s[1]>0]
        return sorted(scored,key=lambda p:-p[1])[:top_n]
if __name__=="__main__":
    r=BM25Retriever().fit(["the cat sat","dogs bark loudly","cat and dog play"])
    print(r.search("cat"))
