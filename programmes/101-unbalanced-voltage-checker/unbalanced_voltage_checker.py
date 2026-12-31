"""Voltage Unbalance Checker (programme 101, code-for-maniacs).

NEMA voltage unbalance % from three line voltages, with motor derating guidance.
Stdlib only. Run directly for a demo:  python3 unbalanced_voltage_checker.py
"""
import math


def voltage_unbalance(vab, vbc, vca):
    if min(vab, vbc, vca) <= 0: raise ValueError("voltages must be positive")
    avg = (vab+vbc+vca)/3
    dev = max(abs(vab-avg), abs(vbc-avg), abs(vca-avg))
    pct = dev/avg*100
    derate = 1.0 if pct <= 1 else 0.95 if pct <= 2 else 0.89 if pct <= 3 else 0.82 if pct <= 4 else 0.75
    return {"avg_v": round(avg,1), "unbalance_percent": round(pct,2),
            "motor_derate_factor": derate, "status": "ok" if pct <= 2 else "investigate"}


if __name__ == "__main__":
    print(voltage_unbalance(415, 408, 420))
