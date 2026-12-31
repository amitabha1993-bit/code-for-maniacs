"""Connected Load & Demand Calculator (programme 091, code-for-maniacs).

Sums connected loads by category, applies demand factors, returns demand kW/kVA and current.
Stdlib only. Run directly for a demo:  python3 connected_load_demand.py
"""
import math


def demand(loads, voltage=415, pf=0.9):
    """loads: list of (name, qty, watts_each, demand_factor 0-1)."""
    if not loads or voltage <= 0 or not 0 < pf <= 1: raise ValueError("invalid input")
    rows, connected, demand_w = [], 0.0, 0.0
    for name, qty, watts, df in loads:
        if qty < 0 or watts < 0 or not 0 <= df <= 1: raise ValueError(f"bad load {name}")
        c = qty * watts; d = c * df
        connected += c; demand_w += d
        rows.append({"name": name, "connected_w": c, "demand_w": round(d, 1)})
    kw = demand_w / 1000; kva = kw / pf
    amps = kva * 1000 / (math.sqrt(3) * voltage)
    return {"rows": rows, "connected_kw": round(connected/1000,3), "demand_kw": round(kw,3),
            "demand_kva": round(kva,3), "current_a": round(amps,2)}


if __name__ == "__main__":
    print(demand([('Lights',20,40,0.8),('AC',4,1500,0.9)]))
