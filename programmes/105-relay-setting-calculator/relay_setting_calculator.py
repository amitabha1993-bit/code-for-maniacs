"""Overcurrent Relay Setting Calculator (programme 105, code-for-maniacs).

IDMT relay pickup and operating time (IEC standard inverse curve).
Stdlib only. Run directly for a demo:  python3 relay_setting_calculator.py
"""
import math


def relay_time(ct_primary, load_a, fault_a, tms=0.1, pickup_factor=1.25):
    if min(ct_primary, load_a, fault_a, tms) <= 0: raise ValueError("positive values required")
    pickup = load_a*pickup_factor
    if fault_a <= pickup: return {"pickup_a": round(pickup,1), "operates": False, "time_s": None}
    psm = fault_a/pickup
    t = tms * 0.14/(psm**0.02 - 1)
    return {"ct_ratio": f"{ct_primary}/5", "pickup_a": round(pickup,1),
            "psm": round(psm,2), "operates": True, "time_s": round(t,3)}


if __name__ == "__main__":
    print(relay_time(200, 150, 1500))
