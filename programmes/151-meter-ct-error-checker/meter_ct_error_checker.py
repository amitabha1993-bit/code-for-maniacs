"""Meter CT Error Checker (programme 151, code-for-maniacs).

Metering error % from CT ratio error and phase angle, combined with meter class accuracy.
Stdlib only. Run directly for a demo:  python3 meter_ct_error_checker.py
"""
import math


def metering_error(ct_ratio_error_percent, phase_minutes, pf=0.9, meter_class=0.5):
    if not 0 < pf <= 1 or meter_class <= 0: raise ValueError("invalid input")
    phase_error = math.tan(math.acos(pf))*(phase_minutes/60)*math.pi/180*100
    total = math.sqrt(ct_ratio_error_percent**2 + phase_error**2 + meter_class**2)
    return {"phase_error_percent": round(phase_error,3), "combined_error_percent": round(total,3),
            "within_class": total <= meter_class*2}


if __name__ == "__main__":
    print(metering_error(0.3, 15))
