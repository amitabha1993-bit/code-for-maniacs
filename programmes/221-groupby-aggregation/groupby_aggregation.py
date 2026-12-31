"""Group-by aggregation. Stdlib only."""
FUNCS={"sum":lambda v:sum(v),"mean":lambda v:sum(v)/len(v) if v else None,
"count":lambda v:len(v),"min":lambda v:min(v) if v else None,
"max":lambda v:max(v) if v else None}
def groupby(rows,group_field,aggregations):
    for f,fn in aggregations.items():
        if fn not in FUNCS: raise ValueError(f"unknown agg {fn}")
    groups={}
    for r in rows: groups.setdefault(r.get(group_field),[]).append(r)
    out={}
    for g,rs in groups.items():
        out[g]={}
        for f,fn in aggregations.items():
            vals=[float(r[f]) for r in rs if r.get(f) not in (None,"")] if fn!="count" else rs
            out[g][f"{f}_{fn}"]=FUNCS[fn](vals)
    return out
if __name__=="__main__":
    print(groupby([{"c":"K","amt":10},{"c":"K","amt":20},{"c":"D","amt":5}],"c",{"amt":"mean"}))
