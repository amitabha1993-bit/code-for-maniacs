"""Solar Battery Bank Sizing (programme 113, code-for-maniacs).

Battery Ah and count from daily load, autonomy days, DoD, voltage and efficiency.
Stdlib only. Run directly for a demo:  python3 solar_battery_bank_sizing.py
"""
import math


def battery_bank(daily_kwh, autonomy_days=1, system_v=48, dod=0.8, efficiency=0.9, battery_ah=200, battery_v=12):
    if min(daily_kwh, autonomy_days, system_v, battery_ah, battery_v) <= 0 or not 0 < dod <= 1: raise ValueError("invalid input")
    needed_ah = daily_kwh*1000*autonomy_days/(system_v*dod*efficiency)
    series = round(system_v/battery_v)
    if series*battery_v != system_v: raise ValueError("battery voltage does not divide system voltage")
    parallel = math.ceil(needed_ah/battery_ah)
    return {"required_ah": round(needed_ah,1), "series": series, "parallel_strings": parallel,
            "total_batteries": series*parallel, "installed_kwh": round(series*parallel*battery_ah*battery_v/1000,2)}


if __name__ == "__main__":
    print(battery_bank(10, autonomy_days=1))
