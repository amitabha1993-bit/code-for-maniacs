"""Normalise CSV headers. Stdlib only."""
import re
def normalise_headers(headers):
    seen={}; out=[]
    for i,h in enumerate(headers):
        name=re.sub(r"[^a-z0-9]+","_",str(h).strip().lower()).strip("_") or f"col_{i+1}"
        if name[0].isdigit(): name="col_"+name
        seen[name]=seen.get(name,0)+1
        out.append(name if seen[name]==1 else f"{name}_{seen[name]}")
    return out
def rename_rows(rows):
    if not rows: return []
    old=list(rows[0].keys()); new=normalise_headers(old); m=dict(zip(old,new))
    return [{m.get(k,k):v for k,v in r.items()} for r in rows]
if __name__=="__main__":
    print(normalise_headers(["Customer Name","Qty (pcs)","Qty (pcs)"]))
