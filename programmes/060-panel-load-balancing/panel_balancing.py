"""Balance single-phase loads across R/Y/B phases (greedy)."""
def balance(loads):
    phases={"R":[],"Y":[],"B":[]}; totals={"R":0,"Y":0,"B":0}
    for name,kw in sorted(loads,key=lambda x:-x[1]):
        p=min(totals,key=totals.get); phases[p].append(name); totals[p]+=kw
    return {"phases":phases,"totals_kw":{k:round(v,2) for k,v in totals.items()}}
