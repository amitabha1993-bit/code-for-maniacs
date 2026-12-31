"""Duplicate key detection. Stdlib only."""
from collections import Counter
def duplicates(rows,key):
    if not key: raise ValueError("key required")
    counts=Counter(r.get(key) for r in rows if r.get(key) not in (None,""))
    dup={k:c for k,c in counts.items() if c>1}
    return {"duplicates":dup,"duplicate_keys":len(dup),
            "extra_rows":sum(c-1 for c in dup.values())}
if __name__=="__main__":
    print(duplicates([{"id":1},{"id":1},{"id":2}],"id"))
