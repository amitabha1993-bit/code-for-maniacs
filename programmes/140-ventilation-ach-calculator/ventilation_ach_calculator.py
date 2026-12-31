"""Ventilation ACH Calculator (programme 140, code-for-maniacs).

Fresh-air requirement by air changes per hour and per-person rate; fan size.
Stdlib only. Run directly for a demo:  python3 ventilation_ach_calculator.py
"""
import math


def ventilation(room_volume_m3, ach=6, occupants=0, litres_per_person_s=10):
    if room_volume_m3 <= 0 or ach <= 0: raise ValueError("positive values required")
    by_ach = room_volume_m3*ach  # m3/h
    by_people = occupants*litres_per_person_s*3.6
    required = max(by_ach, by_people)
    return {"by_ach_cmh": round(by_ach), "by_occupants_cmh": round(by_people),
            "required_cmh": round(required), "required_cfm": round(required*0.5886)}


if __name__ == "__main__":
    print(ventilation(180, ach=6, occupants=20))
