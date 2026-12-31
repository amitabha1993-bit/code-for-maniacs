"""Harmonic Filter Tuning Calculator (programme 147, code-for-maniacs).

Tuned filter capacitor/reactor sizing for a target harmonic order (detuned 4.2/4.7 style).
Stdlib only. Run directly for a demo:  python3 harmonic_filter_tuning.py
"""
import math


def filter_tuning(kvar, voltage_v=415, tune_order=4.7, frequency=50):
    if min(kvar, voltage_v, tune_order) <= 0: raise ValueError("positive values required")
    xc = voltage_v**2/(kvar*1000/3)  # per-phase approx (star)
    capacitance_uf = 1/(2*math.pi*frequency*xc)*1e6
    xl = xc/tune_order**2
    inductance_mh = xl/(2*math.pi*frequency)*1000
    return {"capacitance_uf_per_phase": round(capacitance_uf,1),
            "reactor_mh_per_phase": round(inductance_mh,3),
            "tuned_frequency_hz": round(tune_order*frequency,1), "reactor_percent": round(100/tune_order**2,2)}


if __name__ == "__main__":
    print(filter_tuning(50))
