"""Spell checker ranking vocabulary candidates by edit distance then frequency."""
def _lev(a,b):
    prev=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        cur=[i]
        for j,cb in enumerate(b,1):
            cur.append(min(prev[j]+1,cur[j-1]+1,prev[j-1]+(ca!=cb)))
        prev=cur
    return prev[-1]
class SpellChecker:
    def __init__(self,vocab):
        # vocab: iterable of words or dict word->frequency
        self.freq=dict(vocab) if isinstance(vocab,dict) else {w:1 for w in vocab}
    def suggest(self,word,limit=5,max_distance=2):
        w=word.lower()
        if w in self.freq: return [(w,0)]
        cands=[]
        for cand,freq in self.freq.items():
            if abs(len(cand)-len(w))>max_distance: continue
            d=_lev(w,cand)
            if d<=max_distance: cands.append((d,-freq,cand))
        cands.sort()
        return [(c,d) for d,_,c in cands[:limit]]
    def correct(self,word):
        s=self.suggest(word,limit=1)
        return s[0][0] if s else word
    def correct_text(self,text):
        return " ".join(self.correct(t) if t.isalpha() else t for t in text.split())
if __name__=="__main__":
    print(SpellChecker({"hello":10,"world":5,"help":3}).suggest("helo"))
