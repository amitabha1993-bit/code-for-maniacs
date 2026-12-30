"""Check rows for missing, duplicate and out-of-range values. Stdlib only."""
def check(rows,required,ranges=None):
    ranges=ranges or {}; issues=[]; seen=set()
    for i,row in enumerate(rows):
        for f in required:
            if row.get(f) in (None,""): issues.append((i,f,"missing"))
        for f,(lo,hi) in ranges.items():
            v=row.get(f)
            if isinstance(v,(int,float)) and not lo<=v<=hi: issues.append((i,f,"out of range"))
        key=tuple(sorted(row.items()))
        if key in seen: issues.append((i,"row","duplicate"))
        seen.add(key)
    return {"rows":len(rows),"issues":issues,"clean":not issues}
