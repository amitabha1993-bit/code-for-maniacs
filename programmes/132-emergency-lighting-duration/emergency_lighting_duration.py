"""Emergency Lighting Duration Checker (programme 132, code-for-maniacs).

Battery backup duration for emergency lights and compliance with 1h/3h requirement.
Stdlib only. Run directly for a demo:  python3 emergency_lighting_duration.py
"""
import math


def emergency_duration(battery_wh, load_w, required_hours=3, efficiency=0.85):
    if min(battery_wh, load_w, required_hours) <= 0 or not 0 < efficiency <= 1: raise ValueError("invalid input")
    hours = battery_wh*efficiency/load_w
    return {"duration_hours": round(hours,2), "required_hours": required_hours,
            "compliant": hours >= required_hours,
            "battery_needed_wh": round(load_w*required_hours/efficiency,1)}


if __name__ == "__main__":
    print(emergency_duration(120, 24))
