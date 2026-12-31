"""Profile CSV text: inferred types, nulls, numeric stats, top values."""
import csv, io, statistics
from collections import Counter
def infer_type(values):
    non_empty=[v for v in values if v not in ("",None)]
    if not non_empty: return "empty"
    def is_int(v):
        try: int(v); return True
        except ValueError: return False
    def is_float(v):
        try: float(v); return True
        except ValueError: return False
    if all(is_int(v) for v in non_empty): return "integer"
    if all(is_float(v) for v in non_empty): return "float"
    if all(v.lower() in ("true","false","yes","no") for v in non_empty): return "boolean"
    return "text"
def profile_csv(text):
    reader=csv.DictReader(io.StringIO(text))
    rows=list(reader); columns={}
    for col in reader.fieldnames or []:
        values=[r[col] for r in rows]
        non_empty=[v for v in values if v not in ("",None)]
        col_type=infer_type(values)
        info={"type":col_type,"count":len(values),
              "nulls":len(values)-len(non_empty),
              "unique":len(set(non_empty)),
              "top_values":Counter(non_empty).most_common(3)}
        if col_type in ("integer","float") and non_empty:
            nums=[float(v) for v in non_empty]
            info.update({"min":min(nums),"max":max(nums),
                         "mean":round(statistics.mean(nums),4),
                         "median":statistics.median(nums)})
        columns[col]=info
    return {"rows":len(rows),"columns":columns}
if __name__=="__main__":
    print(profile_csv("name,age,city\nAmit,34,Kolkata\nRiya,28,Delhi\nBob,,Kolkata\n"))
