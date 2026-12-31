"""Spam detection: Naive Bayes words + engineered signal features."""
import math, re
from collections import Counter
SPAM_WORDS={"free","win","winner","prize","cash","offer","click","urgent","lottery","guaranteed","bonus","claim"}
def spam_features(text):
    words=text.split()
    return {
        "urls":len(re.findall(r"https?://|www\.",text)),
        "caps_ratio":round(sum(1 for w in words if len(w)>2 and w.isupper())/max(1,len(words)),3),
        "exclamations":text.count("!"),
        "money_mentions":len(re.findall(r"[₹$€£]\s?\d|rs\.?\s?\d",text.lower())),
        "spam_word_hits":sum(1 for w in re.findall(r"[a-z]+",text.lower()) if w in SPAM_WORDS),
        "digit_ratio":round(sum(c.isdigit() for c in text)/max(1,len(text)),3),
    }
class SpamClassifier:
    def fit(self,messages,labels):
        self.classes_=sorted(set(labels)); self.vocab_=set()
        self.counts_={c:Counter() for c in self.classes_}; self.totals_={c:0 for c in self.classes_}
        cc=Counter(labels)
        for msg,y in zip(messages,labels):
            toks=re.findall(r"[a-z]+",msg.lower()); self.vocab_.update(toks)
            self.counts_[y].update(toks); self.totals_[y]+=len(toks)
        self.log_prior_={c:math.log(cc[c]/len(labels)) for c in self.classes_}
        return self
    def _score(self,msg,label):
        toks=[t for t in re.findall(r"[a-z]+",msg.lower()) if t in self.vocab_]
        V=len(self.vocab_); denom=self.totals_[label]+V
        s=self.log_prior_[label]+sum(math.log((self.counts_[label][t]+1)/denom) for t in toks)
        f=spam_features(msg)
        signal=f["urls"]*1.5+f["spam_word_hits"]*0.8+f["exclamations"]*0.3+f["money_mentions"]*1.0
        return s+(signal if label=="spam" else -signal*0.5)
    def predict(self,messages):
        return [max(self.classes_,key=lambda c:self._score(m,c)) for m in messages]
if __name__=="__main__":
    m=SpamClassifier().fit(["win free cash now","meeting at noon tomorrow","claim your prize free","lunch with team"],
                           ["spam","ham","spam","ham"])
    print(m.predict(["free prize click now","team meeting tomorrow"]))
