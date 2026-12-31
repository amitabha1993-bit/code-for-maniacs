"""Fuse Rating Selector (programme 104, code-for-maniacs).

Selects HRC fuse rating >= 1.25x load current (motor) or >= load (general) from standard sizes.
Stdlib only. Run directly for a demo:  python3 fuse_rating_selector.py
"""
import math


SIZES = [2,4,6,10,16,20,25,32,40,50,63,80,100,125,160,200,250,315,400,500,630]
def select_fuse(load_a, motor=False):
    if load_a <= 0: raise ValueError("load must be positive")
    need = load_a*1.25 if motor else load_a
    for s in SIZES:
        if s >= need: return {"fuse_a": s, "design_current_a": round(need,1), "type": "HRC gG"}
    raise ValueError("load beyond table")


if __name__ == "__main__":
    print(select_fuse(45, motor=True))
