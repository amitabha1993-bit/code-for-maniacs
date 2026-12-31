"""Motor Overload Relay Setting (programme 128, code-for-maniacs).

Overload setting range from FLC and service factor; checks dial setting.
Stdlib only. Run directly for a demo:  python3 motor_overload_setting.py
"""
import math


def overload_setting(flc_a, service_factor=1.15, dial_a=None):
    if flc_a <= 0 or service_factor < 1: raise ValueError("invalid input")
    low, high = flc_a*1.05, flc_a*service_factor
    result = {"setting_range_a": [round(low,2), round(high,2)], "recommended_a": round(flc_a*1.1,2)}
    if dial_a is not None: result["dial_ok"] = low <= dial_a <= high
    return result


if __name__ == "__main__":
    print(overload_setting(28, dial_a=31))
