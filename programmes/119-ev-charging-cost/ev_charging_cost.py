"""EV Charging Cost & Running Cost (programme 119, code-for-maniacs).

Cost per charge, cost per km, and petrol comparison for an EV.
Stdlib only. Run directly for a demo:  python3 ev_charging_cost.py
"""
import math


def ev_cost(energy_kwh, rate_per_kwh, range_km, petrol_price=105, petrol_kmpl=15):
    if min(energy_kwh, rate_per_kwh, range_km, petrol_price, petrol_kmpl) <= 0: raise ValueError("positive values required")
    cost = energy_kwh*rate_per_kwh; per_km = cost/range_km
    petrol_per_km = petrol_price/petrol_kmpl
    return {"charge_cost": round(cost,2), "cost_per_km": round(per_km,2),
            "petrol_cost_per_km": round(petrol_per_km,2),
            "saving_per_km": round(petrol_per_km-per_km,2),
            "saving_percent": round((1-per_km/petrol_per_km)*100,1)}


if __name__ == "__main__":
    print(ev_cost(40, 9, 300))
