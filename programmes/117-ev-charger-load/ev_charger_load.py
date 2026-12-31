"""EV Charger Load Calculator (programme 117, code-for-maniacs).

Added demand and service capacity check for EV chargers with load-management factor.
Stdlib only. Run directly for a demo:  python3 ev_charger_load.py
"""
import math


def ev_load(chargers, existing_demand_kw, sanctioned_kw, management_factor=1.0):
    """chargers: list of kW ratings."""
    if not chargers or min(chargers) <= 0 or sanctioned_kw <= 0 or not 0 < management_factor <= 1: raise ValueError("invalid input")
    ev_kw = sum(chargers)*management_factor
    total = existing_demand_kw + ev_kw
    return {"ev_demand_kw": round(ev_kw,2), "total_demand_kw": round(total,2),
            "headroom_kw": round(sanctioned_kw-total,2), "within_sanction": total <= sanctioned_kw}


if __name__ == "__main__":
    print(ev_load([7.4,7.4,22], 80, 120))
