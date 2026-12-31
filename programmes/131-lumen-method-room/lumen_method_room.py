"""Lumen Method Room Lighting (programme 131, code-for-maniacs).

Number of luminaires by lumen method: N = E*A/(lumens*UF*MF), room index included.
Stdlib only. Run directly for a demo:  python3 lumen_method_room.py
"""
import math


def lumen_method(area_m2, target_lux, lumens_per_fixture, uf=0.6, mf=0.8, length_m=None, width_m=None, height_m=2.8):
    if min(area_m2, target_lux, lumens_per_fixture) <= 0 or not 0 < uf <= 1 or not 0 < mf <= 1: raise ValueError("invalid input")
    n = target_lux*area_m2/(lumens_per_fixture*uf*mf)
    result = {"fixtures_exact": round(n,2), "fixtures_needed": math.ceil(n),
              "achieved_lux": round(math.ceil(n)*lumens_per_fixture*uf*mf/area_m2,1)}
    if length_m and width_m:
        result["room_index"] = round(length_m*width_m/(height_m*(length_m+width_m)),2)
    return result


if __name__ == "__main__":
    print(lumen_method(60, 300, 3600, length_m=10, width_m=6))
