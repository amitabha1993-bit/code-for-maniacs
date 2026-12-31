"""Top-N per group. Stdlib only."""
def top_n(rows,group_field,value_field,n=3,descending=True):
    if n<1: raise ValueError("n >= 1")
    groups={}
    for r in rows: groups.setdefault(r.get(group_field),[]).append(r)
    out={}
    for g,rs in groups.items():
        out[g]=sorted(rs,key=lambda r:float(r[value_field]),reverse=descending)[:n]
    return out
if __name__=="__main__":
    print(top_n([{"c":"K","v":5},{"c":"K","v":9},{"c":"K","v":1}],"c","v",2))
