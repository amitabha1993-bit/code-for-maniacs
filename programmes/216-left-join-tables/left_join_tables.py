"""Left join. Stdlib only."""
def left_join(left,right,key):
    if not key: raise ValueError("key required")
    index={}; right_fields=[]
    for r in right:
        index.setdefault(r.get(key),[]).append(r)
        for k in r:
            if k!=key and k not in right_fields: right_fields.append(k)
    out=[]
    for l in left:
        matches=index.get(l.get(key),[])
        if not matches:
            row=dict(l); row.update({f:None for f in right_fields if f not in row}); out.append(row)
        for r in matches:
            row=dict(l)
            for k,v in r.items():
                if k!=key: row[k if k not in row else k+"_r"]=v
            out.append(row)
    return out
if __name__=="__main__":
    print(left_join([{"id":1},{"id":2}],[{"id":1,"amt":50}],"id"))
