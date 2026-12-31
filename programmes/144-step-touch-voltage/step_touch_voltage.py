"""Step & Touch Voltage Checker (programme 144, code-for-maniacs).

Tolerable step/touch voltage (IEEE 80 simplified) vs calculated values.
Stdlib only. Run directly for a demo:  python3 step_touch_voltage.py
"""
import math


def step_touch(surface_resistivity=2000, clearing_s=0.5, body_kg=70, actual_touch_v=None):
    if min(surface_resistivity, clearing_s) <= 0 or body_kg not in (50,70): raise ValueError("invalid input")
    k = 0.157 if body_kg == 70 else 0.116
    cs = 1 - 0.09*(1-100/surface_resistivity)/(2*0.1+0.09) if surface_resistivity > 100 else 1.0
    touch = (1000+1.5*cs*surface_resistivity)*k/math.sqrt(clearing_s)
    step = (1000+6*cs*surface_resistivity)*k/math.sqrt(clearing_s)
    result = {"tolerable_touch_v": round(touch), "tolerable_step_v": round(step)}
    if actual_touch_v is not None: result["touch_safe"] = actual_touch_v <= touch
    return result


if __name__ == "__main__":
    print(step_touch(actual_touch_v=400))
