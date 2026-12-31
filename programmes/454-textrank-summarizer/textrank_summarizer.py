"""Extractive summarization with TextRank (PageRank over sentence similarity)."""
import math, re
from collections import Counter
def split_sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+",text.strip()) if s.strip()]
def _sim(a,b):
    ca,cb=Counter(re.findall(r"[a-z0-9]+",a.lower())),Counter(re.findall(r"[a-z0-9]+",b.lower()))
    common=set(ca)&set(cb)
    if not common: return 0.0
    denom=math.log(len(ca)+1)+math.log(len(cb)+1)
    return len(common)/denom if denom else 0.0
def summarize(text,n_sentences=3,damping=0.85,iters=100):
    sentences=split_sentences(text)
    if len(sentences)<=n_sentences: return sentences
    n=len(sentences)
    weights=[[0.0 if i==j else _sim(sentences[i],sentences[j]) for j in range(n)] for i in range(n)]
    scores=[1.0/n]*n
    for _ in range(iters):
        new=[]
        for i in range(n):
            s=(1-damping)/n
            for j in range(n):
                out=sum(weights[j])
                if out>0: s+=damping*weights[j][i]/out*scores[j]
            new.append(s)
        scores=new
    chosen=sorted(range(n),key=lambda i:-scores[i])[:n_sentences]
    return [sentences[i] for i in sorted(chosen)]
if __name__=="__main__":
    t="Cats are small animals. Dogs are loyal animals. Cats sleep all day. Quantum physics is complex. Animals need food and care."
    print(summarize(t,2))
