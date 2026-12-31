"""Content-based recommendation from item text profiles."""
import math, re
from collections import Counter
def _tok(t): return re.findall(r"[a-z]+",t.lower())
class ContentRecommender:
    def __init__(self,items):
        # items: {id: text}
        self.items=dict(items)
        df=Counter()
        self.tokens={i:_tok(t) for i,t in items.items()}
        for toks in self.tokens.values(): df.update(set(toks))
        n=len(items)
        self.idf={t:math.log((1+n)/(1+c))+1 for t,c in df.items()}
        self.vectors={i:self._vector(toks) for i,toks in self.tokens.items()}
    def _vector(self,toks):
        counts=Counter(toks)
        vec={t:c*self.idf.get(t,1.0) for t,c in counts.items()}
        norm=math.sqrt(sum(v*v for v in vec.values())) or 1.0
        return {t:v/norm for t,v in vec.items()}
    def recommend(self,liked_ids,n=5,exclude_liked=True):
        profile=Counter()
        for i in liked_ids:
            for t,v in self.vectors.get(i,{}).items(): profile[t]+=v
        norm=math.sqrt(sum(v*v for v in profile.values())) or 1.0
        profile={t:v/norm for t,v in profile.items()}
        scored=[]
        for i,vec in self.vectors.items():
            if exclude_liked and i in liked_ids: continue
            score=sum(profile.get(t,0)*v for t,v in vec.items())
            scored.append((i,round(score,6)))
        return sorted(scored,key=lambda p:-p[1])[:n]
    def similar_items(self,item_id,n=5):
        return self.recommend([item_id],n=n)
if __name__=="__main__":
    r=ContentRecommender({"a":"space rocket planet","b":"space station orbit","c":"cooking recipe kitchen"})
    print(r.recommend(["a"]))
