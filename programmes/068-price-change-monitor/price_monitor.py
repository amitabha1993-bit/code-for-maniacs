"""Compare yesterday vs today prices, flag big changes."""
def changes(old,new,threshold_pct=5):
    out=[]
    for item,price in new.items():
        if item in old and old[item]:
            pct=round((price-old[item])/old[item]*100,1)
            if abs(pct)>=threshold_pct: out.append({"item":item,"old":old[item],"new":price,"change_pct":pct})
    return sorted(out,key=lambda x:-abs(x["change_pct"]))
