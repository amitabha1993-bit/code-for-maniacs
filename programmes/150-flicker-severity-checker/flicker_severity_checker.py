"""Flicker Severity Checker (programme 150, code-for-maniacs).

Short/long-term flicker (Pst/Plt) from 12 Pst values; checks Plt <= 1 guidance.
Stdlib only. Run directly for a demo:  python3 flicker_severity_checker.py
"""
import math


def flicker(pst_values):
    if len(pst_values) != 12 or any(v < 0 for v in pst_values): raise ValueError("need 12 Pst values (2 hours)")
    plt = (sum(v**3 for v in pst_values)/12)**(1/3)
    return {"pst_max": max(pst_values), "plt": round(plt,3), "compliant": plt <= 1.0,
            "pst_over_1": sum(1 for v in pst_values if v > 1)}


if __name__ == "__main__":
    print(flicker([0.7,0.8,0.9,0.6,0.75,0.85,0.7,0.65,0.8,0.9,0.7,0.6]))
