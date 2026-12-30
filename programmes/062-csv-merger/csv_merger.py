"""Merge many CSV exports into one clean table. Stdlib only."""
import csv,io
def merge(texts,dedupe_key=None):
    rows=[]; fields=[]
    for t in texts:
        for row in csv.DictReader(io.StringIO(t)):
            for k in row:
                if k not in fields: fields.append(k)
            rows.append(row)
    if dedupe_key:
        seen=set(); out=[]
        for r in rows:
            if r.get(dedupe_key) not in seen: seen.add(r.get(dedupe_key)); out.append(r)
        rows=out
    return fields,rows
