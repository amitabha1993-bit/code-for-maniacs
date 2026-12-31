"""Text field cleaning. Stdlib only."""
import re
def clean_text(value,mode="lower"):
    if mode not in ("lower","upper","title","none"): raise ValueError("bad mode")
    s=re.sub(r"\s+"," ",str(value)).strip()
    return {"lower":s.lower,"upper":s.upper,"title":s.title,"none":lambda:s}[mode]()
def clean_rows(rows,fields,mode="lower"):
    out=[]
    for r in rows:
        nr=dict(r)
        for f in fields:
            if nr.get(f) is not None: nr[f]=clean_text(nr[f],mode)
        out.append(nr)
    return out
if __name__=="__main__":
    print(clean_rows([{"city":"  KOLKATA   City "}],["city"],"title"))
