"""Semantic cache: reuse answers for near-duplicate questions (TF cosine)."""
import math, re, time
from collections import Counter
def _vec(text):
    return Counter(re.findall(r"[a-z0-9]+",text.lower()))
def _cosine(a,b):
    keys=set(a)|set(b)
    dot=sum(a[k]*b[k] for k in keys)
    na=math.sqrt(sum(v*v for v in a.values())); nb=math.sqrt(sum(v*v for v in b.values()))
    return dot/(na*nb) if na and nb else 0.0
class SemanticCache:
    def __init__(self,threshold=0.85,ttl_seconds=None,max_entries=500):
        self.threshold=threshold; self.ttl=ttl_seconds; self.max_entries=max_entries
        self.entries=[]; self.hits=0; self.misses=0
    def _fresh(self,entry,now):
        return self.ttl is None or now-entry["stored_at"]<=self.ttl
    def get(self,query,now=None):
        now=time.time() if now is None else now
        qv=_vec(query); best=None; best_score=0.0
        for entry in self.entries:
            if not self._fresh(entry,now): continue
            score=_cosine(qv,entry["vector"])
            if score>best_score: best,best_score=entry,score
        if best is not None and best_score>=self.threshold:
            self.hits+=1; best["hits"]+=1
            return {"answer":best["answer"],"matched_query":best["query"],
                    "similarity":round(best_score,4)}
        self.misses+=1; return None
    def put(self,query,answer,now=None):
        now=time.time() if now is None else now
        self.entries=[e for e in self.entries if e["query"]!=query]
        self.entries.append({"query":query,"answer":answer,"vector":_vec(query),
                             "stored_at":now,"hits":0})
        while len(self.entries)>self.max_entries:
            self.entries.pop(0)
        return self
    def stats(self):
        total=self.hits+self.misses
        return {"entries":len(self.entries),"hits":self.hits,"misses":self.misses,
                "hit_rate":round(self.hits/total,4) if total else 0.0}
if __name__=="__main__":
    c=SemanticCache(); c.put("how to reset my password","Use settings > security")
    print(c.get("how do I reset my password"),c.stats())
