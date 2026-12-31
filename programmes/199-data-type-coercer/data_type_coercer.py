"""Schema type coercion. Stdlib only."""
from datetime import datetime
CONV={"int":lambda v:int(float(v)) if isinstance(v,str) and "." in v else int(v),
"float":float,"str":str,
"bool":lambda v:v if isinstance(v,bool) else str(v).strip().lower() in ("true","yes","1","y"),
"date":lambda v:datetime.strptime(str(v),"%Y-%m-%d").date().isoformat()}
def coerce(rows,schema):
    for t in schema.values():
        if t not in CONV: raise ValueError(f"unknown type {t}")
    out=[]; errors=[]
    for i,r in enumerate(rows):
        nr=dict(r)
        for f,t in schema.items():
            if nr.get(f) in (None,""): continue
            try: nr[f]=CONV[t](nr[f])
            except (ValueError,TypeError): errors.append({"row":i,"field":f,"value":r.get(f)})
        out.append(nr)
    return {"records":out,"errors":errors}
if __name__=="__main__":
    print(coerce([{"id":"7","price":"9.5"}],{"id":"int","price":"float"}))
