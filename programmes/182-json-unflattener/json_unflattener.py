"""Unflatten dotted keys. Stdlib only."""
def unflatten(flat,sep="."):
    if not isinstance(flat,dict): raise TypeError("dict required")
    out={}
    for key,value in flat.items():
        parts=str(key).split(sep); cur=out
        for p in parts[:-1]:
            if p in cur and not isinstance(cur[p],dict): raise ValueError(f"conflict at {p}")
            cur=cur.setdefault(p,{})
        cur[parts[-1]]=value
    return out
if __name__=="__main__":
    print(unflatten({"a.b":1,"a.c":2,"d":3}))
