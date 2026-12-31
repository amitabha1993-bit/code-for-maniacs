"""Profile a column in row dicts. Stdlib only."""
def profile(rows, column):
    if not rows: raise ValueError("rows required")
    vals=[r.get(column) for r in rows]
    present=[v for v in vals if v not in (None,"")]
    nums=[]
    for v in present:
        try: nums.append(float(v))
        except (TypeError,ValueError): pass
    out={"column":column,"rows":len(rows),"missing":len(vals)-len(present),
         "unique":len({str(v) for v in present}),"numeric_count":len(nums)}
    if nums:
        out.update(min=min(nums),max=max(nums),mean=sum(nums)/len(nums))
    return out
if __name__=="__main__":
    print(profile([{"qty":2},{"qty":4},{"qty":""}], "qty"))
