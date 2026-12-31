"""Percentage change series. Stdlib only."""
def pct_change(values,periods=1):
    if periods<1: raise ValueError("periods >= 1")
    out=[]
    for i,v in enumerate(values):
        if i<periods: out.append(None); continue
        prev=float(values[i-periods])
        out.append(None if prev==0 else (float(v)-prev)/abs(prev)*100)
    return out
if __name__=="__main__":
    print(pct_change([100,110,99]))
