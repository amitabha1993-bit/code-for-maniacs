"""BOQ Cable Quantity Estimator (programme 157, code-for-maniacs).

Cable BOQ quantity with wastage, drum lengths and drum count from route lengths.
Stdlib only. Run directly for a demo:  python3 boq_cable_quantity.py
"""
import math


def cable_boq(routes_m, wastage_percent=5, drum_length_m=500):
    if not routes_m or any(r <= 0 for r in routes_m) or drum_length_m <= 0: raise ValueError("invalid input")
    net = sum(routes_m); gross = net*(1+wastage_percent/100)
    return {"net_m": net, "with_wastage_m": round(gross,1),
            "drums": math.ceil(gross/drum_length_m), "drum_length_m": drum_length_m}


if __name__ == "__main__":
    print(cable_boq([120,85,60,140]))
