"""Maximum Demand & Billing Demand (programme 153, code-for-maniacs).

Billing demand = max(recorded MD, contract-demand % floor) and MD charges with excess penalty.
Stdlib only. Run directly for a demo:  python3 maximum_demand_metering.py
"""
import math


def billing_demand(recorded_kva, contract_kva, floor_percent=75, rate=350, excess_rate_factor=1.5):
    if min(recorded_kva, contract_kva, rate) <= 0 or not 0 < floor_percent <= 100: raise ValueError("invalid input")
    floor = contract_kva*floor_percent/100
    billed = max(recorded_kva, floor)
    excess = max(0, recorded_kva-contract_kva)
    charge = billed*rate + excess*rate*(excess_rate_factor-1)
    return {"floor_kva": round(floor,2), "billing_demand_kva": round(billed,2),
            "excess_kva": round(excess,2), "md_charge": round(charge,2)}


if __name__ == "__main__":
    print(billing_demand(420, 500))
