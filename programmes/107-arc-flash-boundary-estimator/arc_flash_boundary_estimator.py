"""Arc Flash Boundary Estimator (programme 107, code-for-maniacs).

Simplified incident-energy estimate (IEEE 1584 style, indicative only) and arc-flash boundary.
Stdlib only. Run directly for a demo:  python3 arc_flash_boundary_estimator.py
"""
import math


def arc_flash(fault_ka, clearing_s, distance_mm=455, voltage_kv=0.415):
    if min(fault_ka, clearing_s, distance_mm) <= 0: raise ValueError("positive values required")
    # Indicative approximation only - not a substitute for a full IEEE 1584 study.
    energy = 0.5 * fault_ka * clearing_s * (455/distance_mm)**2 * (1 if voltage_kv<=1 else 1.3)
    boundary_mm = distance_mm * math.sqrt(energy/1.2) if energy > 1.2 else distance_mm
    ppe = "Category 1" if energy <= 4 else "Category 2" if energy <= 8 else "Category 3" if energy <= 25 else "Category 4 / specialist"
    return {"incident_energy_cal_cm2": round(energy,2), "boundary_mm": round(boundary_mm),
            "ppe_hint": ppe, "note": "indicative only; do a full study"}


if __name__ == "__main__":
    print(arc_flash(25, 0.2))
