"""Infer column types. Stdlib only."""
from datetime import datetime
def _kind(v):
    s=str(v).strip()
    if s.lower() in ("true","false","yes","no"): return "bool"
    try: int(s); return "int"
    except ValueError: pass
    try: float(s); return "float"
    except ValueError: pass
    for f in ("%Y-%m-%d","%d/%m/%Y","%d-%m-%Y"):
        try: datetime.strptime(s,f); return "date"
        except ValueError: pass
    return "str"
def infer_type(values):
    vals=[v for v in values if v not in (None,"")]
    if not vals: return "str"
    kinds={_kind(v) for v in vals}
    if kinds=={"int"}: return "int"
    if kinds<={"int","float"}: return "float"
    return kinds.pop() if len(kinds)==1 else "str"
def infer_schema(rows):
    if not rows: raise ValueError("rows required")
    return {k:infer_type([r.get(k) for r in rows]) for k in rows[0]}
if __name__=="__main__":
    print(infer_schema([{"id":"1","price":"9.5","when":"2026-01-01"}]))
