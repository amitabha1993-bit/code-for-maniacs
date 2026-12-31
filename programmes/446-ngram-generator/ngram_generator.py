"""Word n-grams, character n-grams, skip-grams and frequencies."""
import re
from collections import Counter
def _tokens(text): return re.findall(r"[a-z0-9]+",text.lower())
def ngrams(text,n=2,pad=False):
    toks=_tokens(text)
    if pad: toks=["<s>"]*(n-1)+toks+["</s>"]*(n-1)
    return [tuple(toks[i:i+n]) for i in range(len(toks)-n+1)] if len(toks)>=n else []
def char_ngrams(text,n=3):
    s=re.sub(r"\s+"," ",text.lower().strip())
    return [s[i:i+n] for i in range(len(s)-n+1)] if len(s)>=n else []
def skip_grams(text,n=2,k=1):
    toks=_tokens(text); out=[]
    if n!=2: raise ValueError("skip_grams supports bigrams")
    for i in range(len(toks)):
        for gap in range(k+1):
            j=i+1+gap
            if j<len(toks): out.append((toks[i],toks[j]))
    return out
def ngram_frequencies(text,n=2):
    return Counter(ngrams(text,n)).most_common()
if __name__=="__main__": print(ngrams("the cat sat",2),char_ngrams("cat",2))
