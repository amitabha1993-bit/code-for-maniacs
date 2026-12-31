"""Filter row dicts by conditions. Stdlib only."""
OPS={"eq":lambda a,b:a==b,"ne":lambda a,b:a!=b,"gt":lambda a,b:a>b,
"lt":lambda a,b:a<b,"ge":lambda a,b:a>=b,"le":lambda a,b:a<=b,
"contains":lambda a,b:str(b).lower() in str(a).lower(),
"in":lambda a,b:a in b}
def filter_rows(rows, conditions):
    for f,(op,v) in conditions.items():
        if op not in OPS: raise ValueError(f"unknown op {op}")
    out=[]
    for r in rows:
        ok=True
        for f,(op,v) in conditions.items():
            if f not in r or r[f] is None: ok=False; break
            try:
                if not OPS[op](r[f],v): ok=False; break
            except TypeError: ok=False; break
        if ok: out.append(r)
    return out
if __name__=="__main__":
    print(filter_rows([{"city":"Kolkata","qty":5},{"city":"Delhi","qty":1}],{"qty":("gt",2)}))
