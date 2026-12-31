"""Thermography Hotspot Checker (programme 167, code-for-maniacs).

Delta-T severity classification for electrical thermography (NETA style).
Stdlib only. Run directly for a demo:  python3 thermography_hotspot_checker.py
"""
import math


def hotspot(component_c, reference_c, ambient_c=35):
    if component_c < ambient_c or reference_c < ambient_c: raise ValueError("temperatures below ambient")
    delta = component_c-reference_c
    if delta < 1: severity, action = "normal", "monitor"
    elif delta < 10: severity, action = "minor", "schedule repair"
    elif delta < 25: severity, action = "serious", "repair soon"
    elif delta < 40: severity, action = "critical", "repair immediately"
    else: severity, action = "severe", "de-energise and repair"
    return {"delta_t_c": round(delta,1), "severity": severity, "action": action,
            "rise_over_ambient_c": round(component_c-ambient_c,1)}


if __name__ == "__main__":
    print(hotspot(78, 52))
