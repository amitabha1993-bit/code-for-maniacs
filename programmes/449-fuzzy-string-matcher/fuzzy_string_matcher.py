"""Fuzzy matching ratios (difflib-based) with token-sort and partial variants."""
import difflib, re
def _norm(s): return re.sub(r"\s+"," ",s.lower().strip())
def ratio(a,b):
    return round(100*difflib.SequenceMatcher(None,_norm(a),_norm(b)).ratio(),2)
def token_sort_ratio(a,b):
    ta=" ".join(sorted(_norm(a).split())); tb=" ".join(sorted(_norm(b).split()))
    return ratio(ta,tb)
def token_set_ratio(a,b):
    sa,sb=set(_norm(a).split()),set(_norm(b).split())
    inter=" ".join(sorted(sa&sb))
    t1=(inter+" "+" ".join(sorted(sa-sb))).strip()
    t2=(inter+" "+" ".join(sorted(sb-sa))).strip()
    return max(ratio(inter,t1),ratio(inter,t2),ratio(t1,t2))
def partial_ratio(a,b):
    a,b=_norm(a),_norm(b)
    if len(a)>len(b): a,b=b,a
    if not a: return 0.0
    best=0.0
    for i in range(len(b)-len(a)+1):
        best=max(best,difflib.SequenceMatcher(None,a,b[i:i+len(a)]).ratio())
    return round(100*best,2)
def best_match(query,choices,scorer=ratio):
    scored=[(c,scorer(query,c)) for c in choices]
    return max(scored,key=lambda p:p[1]) if scored else (None,0.0)
if __name__=="__main__":
    print(ratio("kolkata","kolkatta"),token_sort_ratio("new york","york new"))
