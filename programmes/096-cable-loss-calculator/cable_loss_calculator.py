"""Cable I2R Loss Calculator (programme 096, code-for-maniacs).

Three-phase cable loss (3*I^2*R*L), annual energy loss and cost; compares two conductor sizes.
Stdlib only. Run directly for a demo:  python3 cable_loss_calculator.py
"""
import math


RESISTIVITY = {"copper": 0.0175, "aluminium": 0.0282}  # ohm-mm2/m
def cable_loss(current_a, length_m, size_mm2, material="copper", hours_per_year=4000, rate=8.0):
    if min(current_a, length_m, size_mm2) <= 0 or material not in RESISTIVITY: raise ValueError("invalid input")
    r_per_m = RESISTIVITY[material]/size_mm2
    loss_w = 3 * current_a**2 * r_per_m * length_m
    kwh = loss_w/1000*hours_per_year
    return {"resistance_ohm_per_km": round(r_per_m*1000,4), "loss_w": round(loss_w,1),
            "annual_kwh": round(kwh,1), "annual_cost": round(kwh*rate,2)}


if __name__ == "__main__":
    print(cable_loss(100, 80, 35))
