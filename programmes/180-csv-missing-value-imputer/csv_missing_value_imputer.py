"""Impute missing values. Stdlib only."""
import statistics
def impute(rows,column,strategy="mean",constant=None):
    if strategy not in ("mean","median","mode","constant"): raise ValueError("bad strategy")
    present=[r.get(column) for r in rows if r.get(column) not in (None,"")]
    if strategy=="constant": fill=constant
    elif not present: raise ValueError("no present values to impute from")
    elif strategy=="mode": fill=statistics.mode(present)
    else:
        nums=[float(v) for v in present]
        fill=statistics.mean(nums) if strategy=="mean" else statistics.median(nums)
    out=[]
    for r in rows:
        nr=dict(r)
        if nr.get(column) in (None,""): nr[column]=fill
        out.append(nr)
    return out
if __name__=="__main__":
    print(impute([{"q":10},{"q":None},{"q":20}],"q"))
