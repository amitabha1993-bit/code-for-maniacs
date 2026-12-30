"""Match purchase register against GSTR-2B by GSTIN + invoice no."""
def match(purchases,gstr2b):
    index={(r["gstin"],r["invoice"]):r for r in gstr2b}; ok=[]; missing=[]; mismatch=[]
    for p in purchases:
        g=index.get((p["gstin"],p["invoice"]))
        if not g: missing.append(p)
        elif abs(g["tax"]-p["tax"])>1: mismatch.append((p,g))
        else: ok.append(p)
    return {"matched":ok,"missing_in_2b":missing,"tax_mismatch":mismatch}
