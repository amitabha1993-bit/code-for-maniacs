"""Language identification from character n-gram profiles (cosine)."""
import math, re
from collections import Counter
def _profile(text,n=3):
    s=" "+re.sub(r"\s+"," ",text.lower().strip())+" "
    return Counter(s[i:i+n] for i in range(len(s)-n+1))
class LanguageDetector:
    def __init__(self,n=3): self.n=n; self.profiles_={}
    def train(self,lang,text):
        self.profiles_[lang]=_profile(text,self.n); return self
    def detect(self,text):
        query=_profile(text,self.n); scores={}
        for lang,prof in self.profiles_.items():
            keys=set(query)|set(prof)
            dot=sum(query[k]*prof[k] for k in keys)
            na=math.sqrt(sum(v*v for v in query.values())); nb=math.sqrt(sum(v*v for v in prof.values()))
            scores[lang]=dot/(na*nb) if na and nb else 0.0
        best=max(scores,key=scores.get)
        return best,scores
if __name__=="__main__":
    d=LanguageDetector()
    d.train("en","the quick brown fox jumps over the lazy dog and runs to the house")
    d.train("es","el zorro marron rapido salta sobre el perro perezoso y corre a la casa")
    print(d.detect("the dog runs to the house")[0])
