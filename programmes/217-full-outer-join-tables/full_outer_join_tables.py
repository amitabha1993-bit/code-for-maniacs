"""Full outer join. Stdlib only."""
def full_outer_join(left,right,key):
    if not key: raise ValueError("key required")
    lfields=[k for r in left for k in r if k!=key]
    rfields=[k for r in right for k in r if k!=key]
    index={}
    for r in right: index.setdefault(r.get(key),[]).append(r)
    out=[]; matched_right=set()
    for l in left:
        matches=index.get(l.get(key),[])
        if not matches:
            row=dict(l); row.update({f:None for f in rfields if f not in row}); out.append(row)
        for r in matches:
            matched_right.add(id(r)); row=dict(l)
            for k,v in r.items():
                if k!=key: row[k if k not in row else k+"_r"]=v
            out.append(row)
    for r in right:
        if id(r) not in matched_right:
            row={key:r.get(key)}; row.update({f:None for f in lfields}); row.update({k:v for k,v in r.items() if k!=key})
            out.append(row)
    return out
if __name__=="__main__":
    print(full_outer_join([{"id":1,"n":"a"}],[{"id":2,"amt":5}],"id"))
