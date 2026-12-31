"""Exact record deduplication. Stdlib only."""
def dedupe(rows,key_fields=None):
    seen=set(); out=[]
    for r in rows:
        key=tuple(r.get(k) for k in key_fields) if key_fields else tuple(sorted((k,str(v)) for k,v in r.items()))
        if key not in seen: seen.add(key); out.append(r)
    return {"records":out,"removed":len(rows)-len(out),"kept":len(out)}
if __name__=="__main__":
    print(dedupe([{"id":1},{"id":1},{"id":2}],["id"]))
