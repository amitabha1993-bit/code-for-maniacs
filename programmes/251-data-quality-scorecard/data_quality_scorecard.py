"""Data quality scorecard. Stdlib only."""
def scorecard(rows,required,ranges=None,key=None):
    if not rows: raise ValueError("rows required")
    ranges=ranges or {}; total=len(rows)
    completeness=[]
    for f in required:
        present=sum(1 for r in rows if r.get(f) not in (None,""))
        completeness.append(present/total)
    comp=sum(completeness)/len(completeness) if completeness else 1.0
    if key:
        keys=[r.get(key) for r in rows if r.get(key) not in (None,"")]
        uniq=len(set(keys))/len(keys) if keys else 0.0
    else: uniq=1.0
    checks=valid=0
    for f,(lo,hi) in ranges.items():
        for r in rows:
            if isinstance(r.get(f),(int,float)):
                checks+=1; valid+= 1 if lo<=r[f]<=hi else 0
    validity=valid/checks if checks else 1.0
    score=round(100*(0.4*comp+0.3*uniq+0.3*validity),2)
    grade="A" if score>=90 else ("B" if score>=75 else ("C" if score>=60 else "D"))
    return {"rows":total,"completeness":round(comp,4),"uniqueness":round(uniq,4),
            "validity":round(validity,4),"score":score,"grade":grade}
if __name__=="__main__":
    print(scorecard([{"id":1,"qty":5},{"id":2,"qty":500}],["id","qty"],{"qty":(0,100)},"id"))
