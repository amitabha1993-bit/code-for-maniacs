"""Duct Static Pressure Estimator (programme 137, code-for-maniacs).

Duct pressure drop from friction rate and equivalent length, fan power estimate.
Stdlib only. Run directly for a demo:  python3 duct_static_pressure.py
"""
import math


def duct_pressure(length_m, fittings_equiv_m, friction_pa_per_m=0.8, airflow_m3_s=2.0, fan_eff=0.65):
    if min(length_m, airflow_m3_s) <= 0 or fittings_equiv_m < 0 or not 0 < fan_eff <= 1: raise ValueError("invalid input")
    total_len = length_m+fittings_equiv_m
    dp = total_len*friction_pa_per_m
    fan_kw = airflow_m3_s*dp/(1000*fan_eff)
    return {"equivalent_length_m": total_len, "pressure_drop_pa": round(dp,1),
            "fan_power_kw": round(fan_kw,3)}


if __name__ == "__main__":
    print(duct_pressure(40, 25))
