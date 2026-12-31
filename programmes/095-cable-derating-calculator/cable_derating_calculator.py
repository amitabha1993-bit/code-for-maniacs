"""Cable Derating Calculator (programme 095, code-for-maniacs).

Derates cable ampacity for ambient temperature, grouping and installation method factors.
Stdlib only. Run directly for a demo:  python3 cable_derating_calculator.py
"""
import math


def derate(base_ampacity, ambient_c=40, grouping_count=1, buried=False):
    if base_ampacity <= 0 or grouping_count < 1: raise ValueError("invalid input")
    temp_factor = max(0.5, 1 - 0.008*max(0, ambient_c-30)) if ambient_c > 30 else min(1.1, 1+0.004*(30-ambient_c))
    group_factor = {1:1.0,2:0.88,3:0.82,4:0.77,5:0.74}.get(grouping_count, 0.70)
    install = 0.90 if buried else 1.0
    derated = base_ampacity*temp_factor*group_factor*install
    return {"base_a": base_ampacity, "temp_factor": round(temp_factor,3),
            "group_factor": group_factor, "install_factor": install,
            "derated_ampacity_a": round(derated,2)}


if __name__ == "__main__":
    print(derate(100, ambient_c=45, grouping_count=3))
