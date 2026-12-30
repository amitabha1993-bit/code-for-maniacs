"""Mini RAG retriever: chunk text, rank by TF-IDF cosine. Stdlib only."""
import math,re
from collections import Counter
def chunk(text,size=40,overlap=10):
    words=text.split(); step=max(1,size-overlap)
    return [" ".join(words[i:i+size]) for i in range(0,len(words),step)] if words else []
def _vec(text,df,n):
    tf=Counter(re.findall(r"[a-z0-9]+",text.lower()))
    return {w:(1+math.log(c))*math.log((n+1)/(df.get(w,0)+1)) for w,c in tf.items()}
def search(docs,query,top=2):
    df=Counter()
    for d in docs: df.update(set(re.findall(r"[a-z0-9]+",d.lower())))
    q=_vec(query,df,len(docs)); scored=[]
    for d in docs:
        v=_vec(d,df,len(docs)); dot=sum(q.get(w,0)*v.get(w,0) for w in q)
        norm=math.sqrt(sum(x*x for x in q.values()))*math.sqrt(sum(x*x for x in v.values())) or 1
        scored.append((round(dot/norm,4),d))
    return sorted(scored,reverse=True)[:top]
