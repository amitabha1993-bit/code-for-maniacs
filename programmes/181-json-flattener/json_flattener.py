"""Flatten nested JSON-like data. Stdlib only."""
def flatten(obj,sep=".",prefix=""):
    if not isinstance(obj,(dict,list)): raise TypeError("dict or list required")
    out={}
    items=obj.items() if isinstance(obj,dict) else enumerate(obj)
    for k,v in items:
        key=f"{prefix}{sep}{k}" if prefix else str(k)
        if isinstance(v,(dict,list)) and v: out.update(flatten(v,sep,key))
        else: out[key]=v
    return out
if __name__=="__main__":
    print(flatten({"a":{"b":1},"c":[10,20]}))
