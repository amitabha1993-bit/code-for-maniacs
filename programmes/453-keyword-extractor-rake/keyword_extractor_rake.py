"""RAKE keyword extraction: candidate phrases scored by degree/frequency."""
import re
from collections import Counter, defaultdict
STOP=set("a an the and or but of at by for with in on to is are was were be been it its this that as from".split())
def extract_keywords(text,top_n=10):
    sentences=re.split(r"[.!?;\n]+",text.lower())
    phrases=[]
    for s in sentences:
        current=[]
        for tok in re.findall(r"[a-z0-9]+",s):
            if tok in STOP:
                if current: phrases.append(current); current=[]
            else: current.append(tok)
        if current: phrases.append(current)
    freq=Counter(); degree=Counter()
    for p in phrases:
        for w in p:
            freq[w]+=1; degree[w]+=len(p)-1
    word_score={w:(degree[w]+freq[w])/freq[w] for w in freq}
    phrase_scores={}
    for p in phrases:
        phrase=" ".join(p)
        phrase_scores[phrase]=sum(word_score[w] for w in p)
    return sorted(phrase_scores.items(),key=lambda kv:-kv[1])[:top_n]
if __name__=="__main__":
    print(extract_keywords("Machine learning models learn from data. Deep learning models use neural networks and data."))
