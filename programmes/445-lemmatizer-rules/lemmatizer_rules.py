"""Dictionary + rule lemmatizer for verbs, nouns and adjectives."""
import re
IRREGULAR={"went":"go","gone":"go","children":"child","men":"man","women":"woman",
"feet":"foot","teeth":"tooth","mice":"mouse","better":"good","best":"good",
"worse":"bad","was":"be","were":"be","am":"be","is":"be","are":"be","had":"have",
"did":"do","saw":"see","took":"take","gave":"give","wrote":"write","bought":"buy",
"thought":"think","brought":"bring","geese":"goose","people":"person","lives":"life"}
def lemmatize(word,pos="n"):
    w=word.lower()
    if w in IRREGULAR: return IRREGULAR[w]
    if pos=="v":
        if w.endswith("ies") and len(w)>4: return w[:-3]+"y"
        if w.endswith("ing") and len(w)>5:
            base=w[:-3]
            if len(base)>=2 and base[-1]==base[-2]: base=base[:-1]
            return base
        if w.endswith("ed") and len(w)>4:
            base=w[:-2]
            if len(base)>=2 and base[-1]==base[-2]: base=base[:-1]
            return base
        if w.endswith("es") and len(w)>4: return w[:-2]
        if w.endswith("s") and len(w)>3: return w[:-1]
    elif pos=="a":
        if w.endswith("iest"): return w[:-4]+"y"
        if w.endswith("ier"): return w[:-3]+"y"
        if w.endswith("est") and len(w)>5: return w[:-3]
        if w.endswith("er") and len(w)>4: return w[:-2]
    else:
        if w.endswith("ies") and len(w)>4: return w[:-3]+"y"
        if w.endswith(("ses","xes","zes","ches","shes")): return w[:-2]
        if w.endswith("s") and not w.endswith("ss") and len(w)>3: return w[:-1]
    return w
def lemmatize_text(text,pos="n"):
    return " ".join(lemmatize(t,pos) for t in re.findall(r"[a-zA-Z]+",text))
if __name__=="__main__": print(lemmatize("children"),lemmatize("running","v"),lemmatize("happier","a"))
