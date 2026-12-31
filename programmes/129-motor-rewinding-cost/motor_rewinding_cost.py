"""Motor Rewinding vs Replace Decision (programme 129, code-for-maniacs).

Compares rewinding cost + efficiency loss vs new motor cost over remaining life.
Stdlib only. Run directly for a demo:  python3 motor_rewinding_cost.py
"""
import math


def rewind_decision(rewind_cost, new_cost, kw, eff_loss_percent=1.5, hours=5000, rate=8.0, years=5):
    if min(rewind_cost, new_cost, kw) <= 0: raise ValueError("positive values required")
    extra_kwh = kw*(eff_loss_percent/100)*hours*years
    rewind_total = rewind_cost + extra_kwh*rate
    return {"rewind_total_cost": round(rewind_total,2), "new_motor_cost": new_cost,
            "extra_energy_kwh": round(extra_kwh),
            "recommendation": "rewind" if rewind_total < new_cost else "replace"}


if __name__ == "__main__":
    print(rewind_decision(18000, 65000, 22))
