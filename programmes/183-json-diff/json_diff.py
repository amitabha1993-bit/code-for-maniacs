"""Recursive JSON diff. Stdlib only."""
def diff(old,new,path=""):
    out={"added":{},"removed":{},"changed":{}}
    if isinstance(old,dict) and isinstance(new,dict):
        for k in old.keys()-new.keys(): out["removed"][f"{path}.{k}".strip(".")]=old[k]
        for k in new.keys()-old.keys(): out["added"][f"{path}.{k}".strip(".")]=new[k]
        for k in old.keys()&new.keys():
            sub=diff(old[k],new[k],f"{path}.{k}".strip("."))
            for s in out: out[s].update(sub[s])
    elif old!=new:
        out["changed"][path or "$"]={"old":old,"new":new}
    return out
if __name__=="__main__":
    print(diff({"a":1,"b":{"c":2}},{"a":1,"b":{"c":3},"d":4}))
