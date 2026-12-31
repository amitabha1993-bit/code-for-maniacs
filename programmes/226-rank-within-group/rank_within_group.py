"""Rank within group. Stdlib only."""
def rank_within(rows,group_field,value_field,descending=True,method="dense"):
    if method not in ("dense","competition"): raise ValueError("bad method")
    groups={}
    for r in rows: groups.setdefault(r.get(group_field),[]).append(r)
    out=[]
    for g,rs in groups.items():
        vals=sorted({float(r[value_field]) for r in rs},reverse=descending)
        ordered=sorted(rs,key=lambda r:float(r[value_field]),reverse=descending)
        for pos,r in enumerate(ordered):
            nr=dict(r)
            nr["rank"]=vals.index(float(r[value_field]))+1 if method=="dense" else \
                1+sum(1 for x in ordered if (float(x[value_field])>float(r[value_field]))==descending and float(x[value_field])!=float(r[value_field]))
            out.append(nr)
    return out
if __name__=="__main__":
    print(rank_within([{"g":"A","v":10},{"g":"A","v":20},{"g":"A","v":20}],"g","v"))
