"""Byte-pair encoding trained on a corpus: learn merges, encode/decode."""
from collections import Counter
class BPETokenizer:
    def __init__(self): self.merges_=[]; self.vocab_={}
    def train(self,text,vocab_size=200):
        words=[list(w)+["</w>"] for w in text.lower().split()]
        base=sorted({s for w in words for s in w})
        self.vocab_={s:i for i,s in enumerate(base)}
        while len(self.vocab_)<vocab_size:
            pairs=Counter()
            for w in words:
                for a,b in zip(w,w[1:]): pairs[(a,b)]+=1
            if not pairs: break
            best=max(pairs,key=lambda p:(pairs[p],p))
            if pairs[best]<2: break
            self.merges_.append(best); merged="".join(best)
            self.vocab_[merged]=len(self.vocab_)
            new_words=[]
            for w in words:
                out=[]; i=0
                while i<len(w):
                    if i<len(w)-1 and (w[i],w[i+1])==best:
                        out.append(merged); i+=2
                    else:
                        out.append(w[i]); i+=1
                new_words.append(out)
            words=new_words
        self._id2tok={i:t for t,i in self.vocab_.items()}
        return self
    def _encode_word(self,word):
        symbols=list(word)+["</w>"]
        for a,b in self.merges_:
            out=[]; i=0
            while i<len(symbols):
                if i<len(symbols)-1 and symbols[i]==a and symbols[i+1]==b:
                    out.append(a+b); i+=2
                else:
                    out.append(symbols[i]); i+=1
            symbols=out
        return symbols
    def encode(self,text):
        ids=[]
        for w in text.lower().split():
            for s in self._encode_word(w):
                if s in self.vocab_: ids.append(self.vocab_[s])
        return ids
    def decode(self,ids):
        text="".join(self._id2tok[i] for i in ids)
        return text.replace("</w>"," ").strip()
if __name__=="__main__":
    t=BPETokenizer().train("low lower lowest low lower low",60)
    print(t.merges_[:5], t.decode(t.encode("low lower")))
