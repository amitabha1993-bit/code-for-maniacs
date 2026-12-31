"""Fuzzy-key deduplication. Stdlib only."""
import re
def _norm(v): return re.sub(r"[^a-z0-9]+","",str(v).lower())
def dedupe_fuzzy(rows,key_fields):
    if not key_fields: raise ValueError("key_fields required")
    seen=set(); out=[]; dropped=[]
    for r in rows:
        key=tuple(_norm(r.get(k,"")) for k in key_fields)
        if key in seen: dropped.append(r)
        else: seen.add(key); out.append(r)
    return {"records":out,"dropped":dropped,"removed":len(dropped)}
if __name__=="__main__":
    print(dedupe_fuzzy([{"name":"Acme Ltd."},{"name":"acme  ltd"}],["name"]))
