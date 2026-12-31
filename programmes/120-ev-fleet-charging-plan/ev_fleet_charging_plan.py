"""EV Fleet Charging Planner (programme 120, code-for-maniacs).

Schedules fleet vehicles across chargers (greedy) and reports finish time and peak load.
Stdlib only. Run directly for a demo:  python3 ev_fleet_charging_plan.py
"""
import math


def fleet_plan(vehicles_kwh, charger_kw, chargers, window_hours=8):
    if not vehicles_kwh or min(vehicles_kwh) <= 0 or charger_kw <= 0 or chargers < 1: raise ValueError("invalid input")
    loads = [0.0]*chargers; assignment = []
    for i, kwh in enumerate(sorted(vehicles_kwh, reverse=True)):
        j = loads.index(min(loads)); hrs = kwh/charger_kw
        loads[j] += hrs; assignment.append({"vehicle_kwh": kwh, "charger": j+1, "hours": round(hrs,2)})
    finish = max(loads)
    return {"assignment": assignment, "finish_hours": round(finish,2),
            "peak_kw": chargers*charger_kw, "fits_window": finish <= window_hours}


if __name__ == "__main__":
    print(fleet_plan([40,30,50,25], 22, 2))
