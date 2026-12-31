"""Null-rate analysis. Stdlib only."""
def null_rates(rows):
    if not rows: raise ValueError("rows required")
    cols=[]
    for r in rows:
        for k in r:
            if k not in cols: cols.append(k)
    rates={}
    for c in cols:
        missing=sum(1 for r in rows if r.get(c) in (None,""))
        rates[c]={"missing":missing,"rate":round(missing/len(rows),4)}
    worst=max(rates,key=lambda c:rates[c]["rate"]) if rates else None
    return {"rows":len(rows),"columns":rates,"worst_column":worst}
if __name__=="__main__":
    print(null_rates([{"a":1,"b":None},{"a":2,"b":""}]))
