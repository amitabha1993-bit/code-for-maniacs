"""Split AC Room Sizing (programme 141, code-for-maniacs).

Cooling load estimate (BTU/TR) from room area, occupants, equipment and sun exposure.
Stdlib only. Run directly for a demo:  python3 split_ac_sizing_room.py
"""
import math


def ac_sizing(area_sqft, occupants=2, equipment_w=300, sunny=False, ceiling_ft=10):
    if area_sqft <= 0: raise ValueError("area must be positive")
    btu = area_sqft*22 + occupants*600 + equipment_w*3.412
    if sunny: btu *= 1.15
    if ceiling_ft > 10: btu *= 1 + (ceiling_ft-10)*0.05
    tr = btu/12000
    size = 1.0 if tr <= 1.1 else 1.5 if tr <= 1.6 else 2.0 if tr <= 2.1 else round(tr*2)/2
    return {"load_btu_hr": round(btu), "tons": round(tr,2), "recommended_tr": size}


if __name__ == "__main__":
    print(ac_sizing(180, occupants=3, sunny=True))
