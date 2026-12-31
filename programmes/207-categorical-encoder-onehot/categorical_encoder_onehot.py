"""One-hot encoding. Stdlib only."""
def one_hot(values,categories=None,handle_unknown="zeros"):
    if handle_unknown not in ("zeros","error"): raise ValueError("bad handle_unknown")
    cats=list(categories) if categories is not None else sorted({str(v) for v in values})
    out=[]
    for v in values:
        if str(v) not in cats and handle_unknown=="error": raise ValueError(f"unknown {v}")
        out.append({c:(1 if str(v)==c else 0) for c in cats})
    return {"categories":cats,"encoded":out}
if __name__=="__main__":
    print(one_hot(["red","blue","red"]))
