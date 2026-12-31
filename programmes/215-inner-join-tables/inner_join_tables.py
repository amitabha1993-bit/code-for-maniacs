"""Inner join. Stdlib only."""
def _merge(l,r,key):
    out=dict(l)
    for k,v in r.items():
        if k==key: continue
        out[k if k not in out else k+"_r"]=v
    return out
def inner_join(left,right,key):
    if not key: raise ValueError("key required")
    index={}
    for r in right: index.setdefault(r.get(key),[]).append(r)
    return [_merge(l,r,key) for l in left for r in index.get(l.get(key),[])]
if __name__=="__main__":
    print(inner_join([{"id":1,"n":"a"},{"id":2,"n":"b"}],[{"id":1,"amt":50}],"id"))
