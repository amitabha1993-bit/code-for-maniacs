"""Extract by dotted/indexed path. Stdlib only."""
import re
def extract(obj,path,default=None):
    if not path: raise ValueError("path required")
    tokens=re.findall(r"[^.\[\]]+|\[(\d+)\]",path)
    # rebuild tokens preserving ints
    parts=[]
    for chunk in path.split("."):
        m=re.match(r"^([^\[]*)((?:\[\d+\])*)$",chunk)
        if not m: return default
        if m.group(1): parts.append(m.group(1))
        parts += [int(x) for x in re.findall(r"\[(\d+)\]",m.group(2))]
    cur=obj
    for p in parts:
        try: cur=cur[p]
        except (KeyError,IndexError,TypeError): return default
    return cur
if __name__=="__main__":
    print(extract({"a":{"b":[{"c":42}]}},"a.b[0].c"))
