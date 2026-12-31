"""CT / PT Ratio Selector (programme 106, code-for-maniacs).

Picks CT primary >= 1.25x load from standard sizes; PT ratio for metering voltage.
Stdlib only. Run directly for a demo:  python3 ct_pt_ratio_selector.py
"""
import math


CT_SIZES = [50,75,100,150,200,250,300,400,500,600,800,1000,1250,1600,2000]
def select_ct_pt(load_a, system_kv=0.415, secondary=5):
    if load_a <= 0 or system_kv <= 0 or secondary not in (1,5): raise ValueError("invalid input")
    need = load_a*1.25
    ct = next((s for s in CT_SIZES if s >= need), None)
    if ct is None: raise ValueError("load beyond CT table")
    pt = "415/110 V" if system_kv <= 0.5 else f"{system_kv:g} kV/110 V"
    return {"ct_ratio": f"{ct}/{secondary}", "ct_primary_a": ct,
            "loading_percent": round(load_a/ct*100,1), "pt_ratio": pt}


if __name__ == "__main__":
    print(select_ct_pt(320, 11))
