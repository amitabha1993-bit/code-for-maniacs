"""Fault Loop Impedance Checker (programme 102, code-for-maniacs).

Zs = Ze + R1+R2; checks against max Zs for MCB type B/C/D to trip in time.
Stdlib only. Run directly for a demo:  python3 fault_loop_impedance.py
"""
import math


MAX_ZS = {"B": 230/(5), "C": 230/(10), "D": 230/(20)}  # per amp basis scaled below
def check_zs(ze_ohm, r1_r2_ohm, mcb_amps, curve="C"):
    if min(ze_ohm, r1_r2_ohm, mcb_amps) < 0 or curve not in MAX_ZS: raise ValueError("invalid input")
    zs = ze_ohm + r1_r2_ohm
    factor = {"B":5,"C":10,"D":20}[curve]
    max_zs = 230/(factor*mcb_amps)
    fault_a = 230/zs if zs else float("inf")
    return {"zs_ohm": round(zs,3), "max_zs_ohm": round(max_zs,3), "fault_current_a": round(fault_a,1),
            "ok": zs <= max_zs}


if __name__ == "__main__":
    print(check_zs(0.35, 0.45, 32, 'C'))
