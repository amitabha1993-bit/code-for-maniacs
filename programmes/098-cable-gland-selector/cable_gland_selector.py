"""Cable Gland Selector (programme 098, code-for-maniacs).

Selects cable gland size from overall cable diameter using a standard gland table.
Stdlib only. Run directly for a demo:  python3 cable_gland_selector.py
"""
import math


GLANDS = [(12,"M16"),(16,"M20"),(21,"M25"),(27,"M32"),(34,"M40"),(43,"M50"),(55,"M63"),(68,"M75")]
def select_gland(cable_od_mm, armoured=False):
    if cable_od_mm <= 0: raise ValueError("diameter must be positive")
    for max_od, size in GLANDS:
        if cable_od_mm <= max_od:
            return {"gland": size, "type": "double-compression armoured" if armoured else "single-compression",
                    "cable_od_mm": cable_od_mm, "max_od_mm": max_od}
    raise ValueError("cable too large for table; use specialist gland")


if __name__ == "__main__":
    print(select_gland(19, armoured=True))
