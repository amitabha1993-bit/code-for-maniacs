"""Incremental load watermark. Stdlib only."""
def incremental(records,watermark=None,time_field="ts",id_field="id"):
    seen=set(); new=[]
    for r in records:
        if time_field not in r: raise ValueError(f"missing {time_field}")
        if watermark is not None and not r[time_field]>watermark: continue
        rid=r.get(id_field)
        if rid is not None:
            if rid in seen: continue
            seen.add(rid)
        new.append(r)
    new_watermark=max((r[time_field] for r in new),default=watermark)
    return {"records":new,"count":len(new),"old_watermark":watermark,
            "new_watermark":new_watermark}
if __name__=="__main__":
    print(incremental([{"id":1,"ts":10},{"id":2,"ts":20},{"id":2,"ts":20}],15))
