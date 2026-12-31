"""Motor Torque Calculator (programme 125, code-for-maniacs).

Shaft torque from power and rpm, plus torque at a geared output speed.
Stdlib only. Run directly for a demo:  python3 motor_torque_calculator.py
"""
import math


def torque(power_kw, rpm, gear_ratio=1.0, gear_eff=0.95):
    if min(power_kw, rpm, gear_ratio) <= 0 or not 0 < gear_eff <= 1: raise ValueError("invalid input")
    t = 9550*power_kw/rpm
    return {"torque_nm": round(t,2), "output_rpm": round(rpm/gear_ratio,1),
            "output_torque_nm": round(t*gear_ratio*gear_eff,2)}


if __name__ == "__main__":
    print(torque(15, 1440, gear_ratio=5))
