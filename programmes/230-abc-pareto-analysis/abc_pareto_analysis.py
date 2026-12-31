"""ABC / Pareto analysis. Stdlib only."""
def abc(items,a_share=0.80,b_share=0.95):
    # items: list of (name, value)
    if not items: raise ValueError("items required")
    if not 0<a_share<b_share<=1: raise ValueError("bad shares")
    total=sum(float(v) for _,v in items)
    if total<=0: raise ValueError("total must be positive")
    out=[]; cum=0.0
    for name,value in sorted(items,key=lambda x:float(x[1]),reverse=True):
        share=float(value)/total; cum+=share
        cls="A" if cum-share<a_share else ("B" if cum-share<b_share else "C")
        out.append({"item":name,"value":float(value),"share":round(share,4),
                    "cumulative_share":round(cum,4),"class":cls})
    return out
if __name__=="__main__":
    print(abc([("pen",80),("book",15),("bag",5)]))
