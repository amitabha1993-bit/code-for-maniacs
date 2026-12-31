"""Unpivot / melt wide data. Stdlib only."""
def melt(rows,id_vars,value_vars,var_name="variable",value_name="value"):
    if not id_vars or not value_vars: raise ValueError("id_vars and value_vars required")
    out=[]
    for r in rows:
        for v in value_vars:
            if v not in r: raise ValueError(f"missing {v}")
            row={k:r.get(k) for k in id_vars}; row[var_name]=v; row[value_name]=r[v]; out.append(row)
    return out
if __name__=="__main__":
    print(melt([{"id":1,"jan":10,"feb":12}],["id"],["jan","feb"]))
