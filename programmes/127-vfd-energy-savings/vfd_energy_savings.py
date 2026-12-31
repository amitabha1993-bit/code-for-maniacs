"""VFD Energy Savings (Affinity Laws) (programme 127, code-for-maniacs).

Fan/pump power by cube law at reduced speed; annual saving vs damper/throttle control.
Stdlib only. Run directly for a demo:  python3 vfd_energy_savings.py
"""
import math


def vfd_savings(rated_kw, speed_ratio, hours=6000, rate=8.0, vfd_eff=0.97):
    if rated_kw <= 0 or not 0 < speed_ratio <= 1 or not 0 < vfd_eff <= 1: raise ValueError("invalid input")
    new_kw = rated_kw*speed_ratio**3/vfd_eff
    saved = (rated_kw-new_kw)*hours
    return {"new_power_kw": round(new_kw,2), "saved_kwh": round(saved),
            "saved_cost": round(saved*rate,2), "saving_percent": round((1-new_kw/rated_kw)*100,1)}


if __name__ == "__main__":
    print(vfd_savings(45, 0.8))
