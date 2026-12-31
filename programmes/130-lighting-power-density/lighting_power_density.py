"""Lighting Power Density Checker (programme 130, code-for-maniacs).

LPD (W/m2) of a lighting layout vs target, total connected lighting load.
Stdlib only. Run directly for a demo:  python3 lighting_power_density.py
"""
import math


def lpd(fixtures, area_m2, target_w_m2=9):
    """fixtures: list of (count, watts_each)."""
    if not fixtures or area_m2 <= 0: raise ValueError("invalid input")
    watts = sum(c*w for c, w in fixtures)
    density = watts/area_m2
    return {"total_w": watts, "lpd_w_m2": round(density,2), "target": target_w_m2,
            "compliant": density <= target_w_m2}


if __name__ == "__main__":
    print(lpd([(20,36),(10,18)], 120))
