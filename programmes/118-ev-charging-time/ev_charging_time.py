"""EV Charging Time Calculator (programme 118, code-for-maniacs).

Charging time from battery kWh, start/target SoC, charger kW and efficiency (taper above 80%).
Stdlib only. Run directly for a demo:  python3 ev_charging_time.py
"""
import math


def charging_time(battery_kwh, start_soc, target_soc, charger_kw, efficiency=0.92):
    if battery_kwh <= 0 or charger_kw <= 0 or not 0 <= start_soc < target_soc <= 100: raise ValueError("invalid SoC/battery")
    energy = battery_kwh*(target_soc-start_soc)/100
    # taper: energy above 80% SoC charges at half rate
    fast_end = min(target_soc, 80)
    fast_kwh = battery_kwh*max(0, fast_end-start_soc)/100
    slow_kwh = energy-fast_kwh
    hours = fast_kwh/(charger_kw*efficiency) + slow_kwh/(charger_kw*0.5*efficiency)
    return {"energy_needed_kwh": round(energy,2), "grid_kwh": round(energy/efficiency,2),
            "hours": round(hours,2), "minutes": round(hours*60)}


if __name__ == "__main__":
    print(charging_time(60, 20, 80, 7.4))
