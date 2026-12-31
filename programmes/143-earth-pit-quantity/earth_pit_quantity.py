"""Earth Pit Quantity Estimator (programme 143, code-for-maniacs).

Number of earth pits in parallel to reach target resistance (with utilisation factor).
Stdlib only. Run directly for a demo:  python3 earth_pit_quantity.py
"""
import math


def earth_pits(single_pit_ohm, target_ohm=1.0, utilisation=0.85):
    if min(single_pit_ohm, target_ohm) <= 0 or not 0 < utilisation <= 1: raise ValueError("invalid input")
    n = math.ceil(single_pit_ohm/(target_ohm*utilisation)) if single_pit_ohm > target_ohm else 1
    achieved = single_pit_ohm/(n*utilisation)
    return {"pits_needed": n, "achieved_ohm": round(achieved,3), "target_ohm": target_ohm}


if __name__ == "__main__":
    print(earth_pits(8, target_ohm=1.0))
