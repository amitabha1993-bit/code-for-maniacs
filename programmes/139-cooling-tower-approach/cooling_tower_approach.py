"""Cooling Tower Approach & Range (programme 139, code-for-maniacs).

Range, approach and effectiveness from hot/cold water and wet-bulb temperatures.
Stdlib only. Run directly for a demo:  python3 cooling_tower_approach.py
"""
import math


def cooling_tower(hot_c, cold_c, wet_bulb_c):
    if not hot_c > cold_c > wet_bulb_c: raise ValueError("need hot > cold > wet-bulb")
    rng, approach = hot_c-cold_c, cold_c-wet_bulb_c
    return {"range_c": round(rng,2), "approach_c": round(approach,2),
            "effectiveness_percent": round(rng/(hot_c-wet_bulb_c)*100,1),
            "status": "good" if approach <= 4 else "check fill/fan/water flow"}


if __name__ == "__main__":
    print(cooling_tower(37, 32, 28))
