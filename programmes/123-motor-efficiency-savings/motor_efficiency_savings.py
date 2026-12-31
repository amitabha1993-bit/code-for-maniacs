"""Motor Efficiency Savings Calculator (programme 123, code-for-maniacs).

Annual saving from replacing a motor with a higher-efficiency (IE3/IE4) motor.
Stdlib only. Run directly for a demo:  python3 motor_efficiency_savings.py
"""
import math


def motor_savings(kw, old_eff, new_eff, hours=6000, rate=8.0, load_factor=0.75):
    if kw <= 0 or not 0 < old_eff < 1 or not 0 < new_eff < 1 or new_eff <= old_eff: raise ValueError("new efficiency must exceed old")
    shaft = kw*load_factor
    old_kwh = shaft/old_eff*hours; new_kwh = shaft/new_eff*hours
    return {"old_kwh": round(old_kwh), "new_kwh": round(new_kwh),
            "saved_kwh": round(old_kwh-new_kwh), "saved_cost": round((old_kwh-new_kwh)*rate,2)}


if __name__ == "__main__":
    print(motor_savings(30, 0.88, 0.93))
