"""Cohort retention. Stdlib only."""
def retention(records):
    # records: dicts with user, cohort, period (int offset >=0)
    cohorts={}
    for r in records:
        if int(r["period"])<0: raise ValueError("period >= 0")
        cohorts.setdefault(r["cohort"],{}).setdefault(int(r["period"]),set()).add(r["user"])
    out={}
    for cohort,periods in sorted(cohorts.items(),key=lambda x:str(x[0])):
        base=len(periods.get(0,set()))
        out[cohort]={p:{"users":len(u),"rate":round(len(u)/base,4) if base else 0.0}
                     for p,u in sorted(periods.items())}
    return out
if __name__=="__main__":
    print(retention([{"user":1,"cohort":"2026-01","period":0},
                     {"user":2,"cohort":"2026-01","period":0},
                     {"user":1,"cohort":"2026-01","period":1}]))
