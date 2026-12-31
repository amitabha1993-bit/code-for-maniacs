"""Lightweight rule stemmer: ordered suffix rules with length guards."""
import re
_RULES=[("ational","ate"),("iveness","ive"),("fulness","ful"),("ousness","ous"),
("ization","ize"),("tional","tion"),("biliti","ble"),("ies","i"),("ied","i"),
("ing",""),("edly",""),("ed",""),("ly",""),("es",""),("s","")]
def stem(word):
    w=word.lower()
    if len(w)<=3: return w
    for suffix,repl in _RULES:
        if w.endswith(suffix) and len(w)-len(suffix)>=3:
            w=w[:-len(suffix)]+repl; break
    if w.endswith("e") and len(w)>4: w=w[:-1]
    # undouble final consonant after -ing/-ed removal (running -> run)
    if len(w)>=4 and w[-1]==w[-2] and w[-1] not in "aeioulsz": w=w[:-1]
    return w
def stem_text(text):
    return " ".join(stem(t) for t in re.findall(r"[a-zA-Z]+",text))
if __name__=="__main__": print([stem(w) for w in ["running","studies","relational","cats","quickly"]])
