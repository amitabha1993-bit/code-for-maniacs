def imbalance_percent(r,y,b):
    avg=(r+y+b)/3
    if avg<=0: raise ValueError("load needed")
    return round(max(abs(r-avg),abs(y-avg),abs(b-avg))/avg*100,2)
def verdict(pct): return "Balanced" if pct<=10 else "Rebalance single-phase loads"
if __name__=="__main__":
    p=imbalance_percent(40,35,30); print(p, verdict(p))
