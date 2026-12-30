"""Read JSON-lines, transform, write JSON-lines. Stdlib only."""
import json
def transform(rows,rename=None,drop=()):
    rename=rename or {}; out=[]
    for r in rows:
        out.append({rename.get(k,k):v for k,v in r.items() if k not in drop})
    return out
def dumps(rows): return "\n".join(json.dumps(r) for r in rows)
def loads(text): return [json.loads(l) for l in text.splitlines() if l.strip()]
