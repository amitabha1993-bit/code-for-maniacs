"""AHU Airflow Calculator (programme 136, code-for-maniacs).

Supply airflow (CFM/CMH) from sensible cooling load and temperature difference.
Stdlib only. Run directly for a demo:  python3 hvac_ahu_airflow.py
"""
import math


def ahu_airflow(sensible_kw, delta_t_c=10):
    if sensible_kw <= 0 or delta_t_c <= 0: raise ValueError("positive values required")
    m3_s = sensible_kw/(1.21*delta_t_c)  # rho*cp approx 1.21 kJ/m3K
    return {"airflow_m3_s": round(m3_s,3), "airflow_cmh": round(m3_s*3600),
            "airflow_cfm": round(m3_s*2118.9)}


if __name__ == "__main__":
    print(ahu_airflow(35))
