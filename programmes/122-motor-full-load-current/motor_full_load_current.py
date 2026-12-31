"""Motor Full Load Current Calculator (programme 122, code-for-maniacs).

FLC from kW/HP, voltage, pf and efficiency, single or three phase.
Stdlib only. Run directly for a demo:  python3 motor_full_load_current.py
"""
import math


def flc(power_kw, voltage=415, pf=0.85, efficiency=0.9, phases=3):
    if power_kw <= 0 or voltage <= 0 or not 0 < pf <= 1 or not 0 < efficiency <= 1 or phases not in (1,3): raise ValueError("invalid input")
    watts = power_kw*1000/efficiency
    amps = watts/(math.sqrt(3)*voltage*pf) if phases == 3 else watts/(voltage*pf)
    return {"flc_a": round(amps,2), "input_kw": round(power_kw/efficiency,3), "hp": round(power_kw/0.746,2)}


if __name__ == "__main__":
    print(flc(15))
