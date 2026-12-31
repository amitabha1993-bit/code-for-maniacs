"""Cosine similarity for vectors and raw texts (term-frequency vectors)."""
import math, re
from collections import Counter
def cosine_similarity(a,b):
    if isinstance(a,str) and isinstance(b,str):
        ca,cb=Counter(re.findall(r"[a-z0-9]+",a.lower())),Counter(re.findall(r"[a-z0-9]+",b.lower()))
        keys=set(ca)|set(cb)
        a=[ca[k] for k in keys]; b=[cb[k] for k in keys]
    dot=sum(x*y for x,y in zip(a,b))
    na=math.sqrt(sum(x*x for x in a)); nb=math.sqrt(sum(y*y for y in b))
    return dot/(na*nb) if na and nb else 0.0
def most_similar(query,docs,top_n=3):
    scored=[(i,cosine_similarity(query,d)) for i,d in enumerate(docs)]
    return sorted(scored,key=lambda p:-p[1])[:top_n]
def pairwise_similarity(docs):
    return [[round(cosine_similarity(a,b),6) for b in docs] for a in docs]
if __name__=="__main__": print(cosine_similarity("cat sat","cat ran"))
