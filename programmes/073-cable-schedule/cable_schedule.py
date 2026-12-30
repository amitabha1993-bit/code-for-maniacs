"""Cable schedule rows with length, size and voltage-drop check."""
def schedule(runs):
    out=[]
    for r in runs:
        drop_pct=round(2*r["length_m"]*r["current_a"]*0.0175/r["size_sqmm"]/r["voltage"]*100,2)
        out.append({**r,"drop_pct":drop_pct,"ok":drop_pct<=3})
    return out
