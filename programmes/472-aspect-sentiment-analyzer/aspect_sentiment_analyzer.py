"""Aspect-based sentiment: score each aspect from sentiment words near it."""
import re
POS={"good","great","excellent","amazing","love","best","fast","fresh","tasty","clean","friendly","cheap","beautiful","smooth","bright"}
NEG={"bad","terrible","awful","hate","worst","slow","stale","dirty","rude","expensive","ugly","broken","dim","noisy","poor"}
def aspect_sentiment(text,aspects,window=6):
    clauses=re.split(r"\bbut\b|\bhowever\b|[,;]",text.lower())
    tokens=re.findall(r"[a-z]+",text.lower())
    results={}
    for aspect in aspects:
        aspect_tokens=aspect.lower().split()
        positions=[i for i in range(len(tokens)-len(aspect_tokens)+1)
                   if tokens[i:i+len(aspect_tokens)]==aspect_tokens]
        if not positions:
            results[aspect]={"mentions":0,"score":0,"label":"not mentioned"}
            continue
        score=0
        for clause in clauses:
            ctoks=re.findall(r"[a-z]+",clause)
            if not any(ctoks[i:i+len(aspect_tokens)]==aspect_tokens
                       for i in range(len(ctoks)-len(aspect_tokens)+1)):
                continue
            score+=sum(1 for t in ctoks if t in POS)-sum(1 for t in ctoks if t in NEG)
        label="positive" if score>0 else "negative" if score<0 else "neutral"
        results[aspect]={"mentions":len(positions),"score":score,"label":label}
    return results
if __name__=="__main__":
    print(aspect_sentiment("The food was tasty and fresh but service was slow and rude",
                           ["food","service","price"]))
