"""Set similarities plus MinHash signatures for fast Jaccard estimation."""
import hashlib, re
def _shingles(text,n=2):
    toks=re.findall(r"[a-z0-9]+",text.lower())
    if len(toks)<n: return set(toks)
    return {" ".join(toks[i:i+n]) for i in range(len(toks)-n+1)}
def jaccard(a,b):
    sa,sb=(a,b) if isinstance(a,(set,frozenset)) else (_shingles(a),_shingles(b))
    if not sa and not sb: return 1.0
    return len(sa&sb)/len(sa|sb) if sa|sb else 0.0
def dice(a,b):
    sa,sb=_shingles(a),_shingles(b)
    return 2*len(sa&sb)/(len(sa)+len(sb)) if sa or sb else 1.0
def overlap_coefficient(a,b):
    sa,sb=_shingles(a),_shingles(b)
    return len(sa&sb)/min(len(sa),len(sb)) if sa and sb else 0.0
def minhash_signature(text,k=64,shingle=2):
    shingles=_shingles(text,shingle); sig=[]
    for seed in range(k):
        best=None
        for s in shingles:
            h=int(hashlib.md5(f"{seed}:{s}".encode()).hexdigest(),16)
            if best is None or h<best: best=h
        sig.append(best if best is not None else 0)
    return sig
def estimate_jaccard(sig_a,sig_b):
    return sum(1 for x,y in zip(sig_a,sig_b) if x==y)/len(sig_a)
if __name__=="__main__": print(jaccard("the cat sat","the cat ran"))
