"""EV Connector Compatibility Checker (programme 121, code-for-maniacs).

Checks vehicle inlet vs charger connector and max achievable power.
Stdlib only. Run directly for a demo:  python3 ev_connector_compatibility.py
"""
import math


CONNECTORS = {"CCS2": 350, "CHAdeMO": 100, "Type2": 43, "GB/T": 250, "Type1": 19}
def compatible(vehicle_inlet, charger_connector, vehicle_max_kw, charger_kw):
    if vehicle_inlet not in CONNECTORS or charger_connector not in CONNECTORS: raise ValueError("unknown connector")
    if min(vehicle_max_kw, charger_kw) <= 0: raise ValueError("power must be positive")
    match = vehicle_inlet == charger_connector
    power = min(vehicle_max_kw, charger_kw, CONNECTORS[charger_connector]) if match else 0
    return {"compatible": match, "max_power_kw": power,
            "note": "ok" if match else "adapter or different charger needed"}


if __name__ == "__main__":
    print(compatible('CCS2','CCS2',120,150))
