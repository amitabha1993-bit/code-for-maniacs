"""Earthing Strip Sizing Calculator (programme 142, code-for-maniacs).

Earth strip cross-section from fault current and duration (thermal withstand, k factor).
Stdlib only. Run directly for a demo:  python3 earthing_strip_sizing.py
"""
import math


def strip_size(fault_a, duration_s=1.0, material="gi"):
    k = {"gi": 80, "copper": 159, "aluminium": 105}.get(material)
    if k is None or min(fault_a, duration_s) <= 0: raise ValueError("invalid input")
    area = fault_a*math.sqrt(duration_s)/k
    standard = next((s for s in [25,50,75,100,150,200,300,400,600] if s >= area), None)
    return {"required_mm2": round(area,1), "standard_mm2": standard, "material": material}


if __name__ == "__main__":
    print(strip_size(10000, 1.0, 'gi'))
