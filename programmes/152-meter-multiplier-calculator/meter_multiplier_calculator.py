"""Meter Multiplier Calculator (programme 152, code-for-maniacs).

Multiplying factor from CT/PT ratios and meter constant; converts dial reading to kWh.
Stdlib only. Run directly for a demo:  python3 meter_multiplier_calculator.py
"""
import math


def meter_multiplier(ct_primary, ct_secondary, pt_primary_v, pt_secondary_v, reading_diff=None):
    if min(ct_primary, ct_secondary, pt_primary_v, pt_secondary_v) <= 0: raise ValueError("positive values required")
    mf = (ct_primary/ct_secondary)*(pt_primary_v/pt_secondary_v)
    result = {"ct_ratio": ct_primary/ct_secondary, "pt_ratio": round(pt_primary_v/pt_secondary_v,3),
              "multiplying_factor": round(mf,3)}
    if reading_diff is not None:
        if reading_diff < 0: raise ValueError("reading diff negative")
        result["energy_kwh"] = round(reading_diff*mf,2)
    return result


if __name__ == "__main__":
    print(meter_multiplier(200, 5, 11000, 110, reading_diff=125.4))
