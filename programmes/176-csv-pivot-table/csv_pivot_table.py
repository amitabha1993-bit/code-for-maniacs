"""Pivot table from row dicts. Stdlib only."""
def pivot(rows,index,columns,values,agg="sum"):
    if agg not in ("sum","count","mean"): raise ValueError("agg must be sum/count/mean")
    buckets={}
    for r in rows:
        if index not in r or columns not in r: raise ValueError("missing pivot field")
        buckets.setdefault(r[index],{}).setdefault(r[columns],[]).append(r.get(values))
    out={}
    for i,cols in buckets.items():
        out[i]={}
        for c,vs in cols.items():
            nums=[float(v) for v in vs if v not in (None,"")]
            out[i][c]=len(vs) if agg=="count" else (sum(nums) if agg=="sum" else (sum(nums)/len(nums) if nums else None))
    return out
if __name__=="__main__":
    print(pivot([{"r":"E","p":"A","v":10},{"r":"E","p":"B","v":5},{"r":"E","p":"A","v":2}],"r","p","v"))
