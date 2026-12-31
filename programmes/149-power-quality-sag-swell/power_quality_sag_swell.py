"""Voltage Sag / Swell Classifier (programme 149, code-for-maniacs).

Classifies retained voltage and duration (ITIC/SEMI style bands) for PQ events.
Stdlib only. Run directly for a demo:  python3 power_quality_sag_swell.py
"""
import math


def sag_swell(retained_percent, duration_s):
    if retained_percent < 0 or duration_s <= 0: raise ValueError("invalid input")
    if retained_percent < 10: kind = "interruption"
    elif retained_percent < 90: kind = "sag"
    elif retained_percent <= 110: kind = "normal"
    else: kind = "swell"
    band = "instantaneous" if duration_s <= 0.5 else "momentary" if duration_s <= 3 else "temporary" if duration_s <= 60 else "sustained"
    return {"event": kind, "duration_band": band,
            "severity": "high" if kind in ("interruption",) or (kind=="sag" and retained_percent<50) else "medium" if kind!="normal" else "none"}


if __name__ == "__main__":
    print(sag_swell(65, 0.2))
