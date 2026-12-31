"""Chiller COP / IPLV Calculator (programme 138, code-for-maniacs).

COP, EER and kW/TR from cooling output and power input; efficiency rating.
Stdlib only. Run directly for a demo:  python3 chiller_cop_calculator.py
"""
import math


def chiller_cop(cooling_kw, power_kw):
    if min(cooling_kw, power_kw) <= 0: raise ValueError("positive values required")
    cop = cooling_kw/power_kw; tr = cooling_kw/3.517
    return {"cop": round(cop,2), "eer": round(cop*3.412,2), "tons": round(tr,2),
            "kw_per_tr": round(power_kw/tr,3),
            "rating": "excellent" if cop >= 6 else "good" if cop >= 5 else "average" if cop >= 4 else "poor"}


if __name__ == "__main__":
    print(chiller_cop(350, 62))
