"""Solar DC Cable Loss Calculator (programme 114, code-for-maniacs).

DC cable voltage drop and loss percent for a PV string run; checks 2% guidance.
Stdlib only. Run directly for a demo:  python3 solar_cable_loss.py
"""
import math


def dc_cable_loss(current_a, length_m, size_mm2, string_v, material="copper"):
    rho = {"copper":0.0175,"aluminium":0.0282}.get(material)
    if rho is None or min(current_a, length_m, size_mm2, string_v) <= 0: raise ValueError("invalid input")
    drop = 2*current_a*(rho/size_mm2)*length_m
    return {"voltage_drop_v": round(drop,2), "drop_percent": round(drop/string_v*100,2),
            "loss_w": round(drop*current_a,1), "ok": drop/string_v*100 <= 2}


if __name__ == "__main__":
    print(dc_cable_loss(13, 30, 4, 600))
