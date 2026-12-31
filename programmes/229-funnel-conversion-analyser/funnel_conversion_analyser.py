"""Funnel conversion analysis. Stdlib only."""
def funnel(stages):
    # stages: list of (name, count)
    if len(stages)<2: raise ValueError("need at least 2 stages")
    for name,count in stages:
        if count<0: raise ValueError("counts >= 0")
    first=stages[0][1]; out=[]
    for i,(name,count) in enumerate(stages):
        prev=stages[i-1][1] if i else count
        out.append({"stage":name,"count":count,
            "step_conversion":round(count/prev,4) if prev else 0.0,
            "overall_conversion":round(count/first,4) if first else 0.0,
            "dropoff":(prev-count) if i else 0,
            "increased":bool(i and count>prev)})
    return out
if __name__=="__main__":
    print(funnel([("visit",1000),("signup",400),("pay",100)]))
