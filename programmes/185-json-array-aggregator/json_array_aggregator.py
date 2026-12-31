"""Aggregate JSON record arrays. Stdlib only."""
def aggregate(records,field,group_by=None):
    if not records: raise ValueError("records required")
    groups={}
    for r in records:
        if field not in r: raise ValueError(f"missing {field}")
        key=r.get(group_by) if group_by else "all"
        groups.setdefault(key,[]).append(float(r[field]))
    return {k:{"count":len(v),"sum":sum(v),"mean":sum(v)/len(v),"min":min(v),"max":max(v)}
            for k,v in groups.items()}
if __name__=="__main__":
    print(aggregate([{"city":"K","amt":10},{"city":"K","amt":20},{"city":"D","amt":5}],"amt","city"))
