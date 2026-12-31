"""Motor Slip & Synchronous Speed (programme 126, code-for-maniacs).

Synchronous speed from poles/frequency, slip %, actual rotor speed and rotor frequency.
Stdlib only. Run directly for a demo:  python3 motor_slip_speed.py
"""
import math


def slip(poles, frequency=50, rotor_rpm=None, slip_percent=None):
    if poles <= 0 or poles % 2 or frequency <= 0: raise ValueError("poles must be positive even number")
    ns = 120*frequency/poles
    if rotor_rpm is not None:
        s = (ns-rotor_rpm)/ns*100
    elif slip_percent is not None:
        s = slip_percent; rotor_rpm = ns*(1-s/100)
    else: raise ValueError("give rotor_rpm or slip_percent")
    return {"sync_rpm": ns, "rotor_rpm": round(rotor_rpm,1), "slip_percent": round(s,3),
            "rotor_freq_hz": round(frequency*s/100,3)}


if __name__ == "__main__":
    print(slip(4, rotor_rpm=1440))
