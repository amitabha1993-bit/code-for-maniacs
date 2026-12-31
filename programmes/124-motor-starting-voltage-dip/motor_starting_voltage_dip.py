"""Motor Starting Voltage Dip (programme 124, code-for-maniacs).

Voltage dip at bus during DOL/star-delta starting from source kVA and starting kVA.
Stdlib only. Run directly for a demo:  python3 motor_starting_voltage_dip.py
"""
import math


def voltage_dip(motor_kw, source_kva, start_multiple=6, method="dol", pf=0.85, eff=0.9):
    if min(motor_kw, source_kva) <= 0 or method not in ("dol","star-delta","soft"): raise ValueError("invalid input")
    factor = {"dol":1.0,"star-delta":1/3,"soft":0.4}[method]
    start_kva = motor_kw/(eff*pf)*start_multiple*factor
    dip = start_kva/(source_kva+start_kva)*100
    return {"starting_kva": round(start_kva,1), "dip_percent": round(dip,2),
            "acceptable": dip <= 10, "method": method}


if __name__ == "__main__":
    print(voltage_dip(55, 1000, method='star-delta'))
