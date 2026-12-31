"""Multinomial Naive Bayes over word counts with Laplace smoothing."""
import math, re
from collections import Counter, defaultdict
def _tok(t): return re.findall(r"[a-z0-9]+", t.lower())
class MultinomialNB:
    def __init__(self, alpha=1.0): self.alpha=alpha
    def fit(self, docs, labels):
        self.classes_=sorted(set(labels)); self.vocab_=set()
        self.counts_={c:Counter() for c in self.classes_}
        self.totals_={c:0 for c in self.classes_}; cc=Counter(labels)
        for d,y in zip(docs,labels):
            toks=_tok(d); self.vocab_.update(toks)
            self.counts_[y].update(toks); self.totals_[y]+=len(toks)
        n=len(labels); self.log_prior_={c:math.log(cc[c]/n) for c in self.classes_}
        return self
    def predict_log_proba(self, doc):
        toks=[t for t in _tok(doc) if t in self.vocab_]; V=len(self.vocab_); out={}
        for c in self.classes_:
            denom=self.totals_[c]+self.alpha*V; s=self.log_prior_[c]
            for t in toks: s+=math.log((self.counts_[c][t]+self.alpha)/denom)
            out[c]=s
        return out
    def predict(self, docs):
        return [max(self.predict_log_proba(d), key=lambda c:self.predict_log_proba(d)[c]) for d in docs]
if __name__=="__main__":
    m=MultinomialNB().fit(["good nice","bad awful","good great","bad poor"],["pos","neg","pos","neg"])
    print(m.predict(["good","awful"]))
