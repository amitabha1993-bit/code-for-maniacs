"""Filter JSONL lines. Stdlib only."""
import json
def filter_jsonl(lines,field,value):
    kept=[]; errors=0
    for line in lines:
        if not str(line).strip(): continue
        try: obj=json.loads(line)
        except json.JSONDecodeError: errors+=1; continue
        if isinstance(obj,dict) and obj.get(field)==value: kept.append(obj)
    return {"records":kept,"errors":errors,"kept":len(kept)}
if __name__=="__main__":
    print(filter_jsonl(['{"s":"ok","v":1}','bad','{"s":"no","v":2}'],"s","ok"))
