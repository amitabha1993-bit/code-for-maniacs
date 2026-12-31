"""Load Profile Analyser (programme 094, code-for-maniacs).

Analyses hourly kW profile: energy, peak/off-peak split, peak hour, load factor.
Stdlib only. Run directly for a demo:  python3 load_profile_analyser.py
"""
import math


def analyse_profile(hourly_kw, peak_hours=range(18,22)):
    if len(hourly_kw) != 24 or any(v < 0 for v in hourly_kw): raise ValueError("need 24 non-negative hourly values")
    peak_set = set(peak_hours)
    energy = sum(hourly_kw); peak_e = sum(v for i,v in enumerate(hourly_kw) if i in peak_set)
    peak = max(hourly_kw)
    return {"energy_kwh": round(energy,2), "peak_kw": peak, "peak_hour": hourly_kw.index(peak),
            "avg_kw": round(energy/24,3), "load_factor": round((energy/24)/peak,4) if peak else 0,
            "peak_energy_kwh": round(peak_e,2), "offpeak_energy_kwh": round(energy-peak_e,2)}


if __name__ == "__main__":
    print(analyse_profile([50]*18+[120]*4+[60]*2))
