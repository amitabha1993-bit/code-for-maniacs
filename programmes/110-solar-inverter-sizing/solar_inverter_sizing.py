"""Solar Inverter Sizing Calculator (programme 110, code-for-maniacs).

DC/AC ratio check and recommended inverter kW for a given array kWp.
Stdlib only. Run directly for a demo:  python3 solar_inverter_sizing.py
"""
import math


def inverter_size(array_kwp, target_dc_ac=1.25):
    if array_kwp <= 0 or not 1.0 <= target_dc_ac <= 1.5: raise ValueError("invalid input")
    rec = array_kwp/target_dc_ac
    standard = [3,5,6,8,10,12,15,20,25,30,40,50,60,80,100]
    chosen = min(standard, key=lambda s: abs(s-rec))
    return {"array_kwp": array_kwp, "recommended_kw": round(rec,2),
            "nearest_standard_kw": chosen, "dc_ac_ratio": round(array_kwp/chosen,3)}


if __name__ == "__main__":
    print(inverter_size(12.5))
