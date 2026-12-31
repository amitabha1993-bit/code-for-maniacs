"""Topic discovery: TF-IDF vectors clustered with k-means, labelled by top terms."""
import math, random, re
from collections import Counter
STOP=set("the a an and or of to in is are was for on with as by at from".split())
def _tok(t): return [w for w in re.findall(r"[a-z]+",t.lower()) if w not in STOP and len(w)>2]
def cluster_topics(docs,k=3,seed=42,top_terms=5):
    tokenised=[_tok(d) for d in docs]
    df=Counter()
    for toks in tokenised: df.update(set(toks))
    vocab=sorted(df); idx={t:i for i,t in enumerate(vocab)}; n=len(docs)
    idf={t:math.log((1+n)/(1+df[t]))+1 for t in vocab}
    vectors=[]
    for toks in tokenised:
        counts=Counter(toks); vec=[0.0]*len(vocab)
        for t,c in counts.items(): vec[idx[t]]=c*idf[t]
        norm=math.sqrt(sum(v*v for v in vec)) or 1.0
        vectors.append([v/norm for v in vec])
    rng=random.Random(seed)
    cents=[vectors[i][:] for i in rng.sample(range(n),min(k,n))]
    labels=[0]*n
    for _ in range(50):
        new=[max(range(len(cents)),key=lambda c:sum(a*b for a,b in zip(v,cents[c])))
             for v in vectors]
        if new==labels: break
        labels=new
        for c in range(len(cents)):
            members=[vectors[i] for i in range(n) if labels[i]==c]
            if members:
                cents[c]=[sum(m[j] for m in members)/len(members) for j in range(len(vocab))]
    topics=[]
    for c in range(len(cents)):
        top=sorted(range(len(vocab)),key=lambda j:-cents[c][j])[:top_terms]
        topics.append({"cluster":c,"top_terms":[vocab[j] for j in top],
                       "documents":[i for i in range(n) if labels[i]==c]})
    return {"labels":labels,"topics":topics}
if __name__=="__main__":
    docs=["cat dog pet animal","dog puppy pet","stock market money bank","bank loan money finance"]
    print(cluster_topics(docs,2))
