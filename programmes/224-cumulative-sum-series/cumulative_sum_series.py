"""Cumulative series. Stdlib only."""
def cumulative(values):
    total=0.0; out=[]
    for i,v in enumerate(values,1):
        total+=float(v); out.append({"index":i,"value":v,"cumsum":total,"cummean":total/i})
    return out
if __name__=="__main__":
    print(cumulative([10,20,30]))
