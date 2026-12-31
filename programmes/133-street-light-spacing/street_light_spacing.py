"""Street Light Spacing Calculator (programme 133, code-for-maniacs).

Pole spacing from mounting height and spacing/height ratio; poles per km and load.
Stdlib only. Run directly for a demo:  python3 street_light_spacing.py
"""
import math


def street_spacing(height_m, ratio=3.5, road_km=1.0, watt_per_light=90):
    if min(height_m, ratio, road_km) <= 0: raise ValueError("positive values required")
    spacing = height_m*ratio
    poles = math.ceil(road_km*1000/spacing)+1
    return {"spacing_m": round(spacing,1), "poles": poles,
            "total_load_kw": round(poles*watt_per_light/1000,2)}


if __name__ == "__main__":
    print(street_spacing(9, road_km=2))
