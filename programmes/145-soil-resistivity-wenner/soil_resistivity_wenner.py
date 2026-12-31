"""Soil Resistivity (Wenner Method) (programme 145, code-for-maniacs).

Soil resistivity rho = 2*pi*a*R from Wenner four-pin readings, averaged.
Stdlib only. Run directly for a demo:  python3 soil_resistivity_wenner.py
"""
import math


def wenner(spacing_m, resistances_ohm):
    if spacing_m <= 0 or not resistances_ohm or any(r <= 0 for r in resistances_ohm): raise ValueError("invalid input")
    values = [2*math.pi*spacing_m*r for r in resistances_ohm]
    avg = sum(values)/len(values)
    soil = "wet clay" if avg < 50 else "moist soil" if avg < 150 else "dry soil" if avg < 500 else "rocky - chemical earthing advised"
    return {"resistivity_ohm_m": [round(v,1) for v in values], "average_ohm_m": round(avg,1), "soil_hint": soil}


if __name__ == "__main__":
    print(wenner(2, [4.1, 3.9, 4.3]))
