"""Solar Shadow Loss Estimator (programme 115, code-for-maniacs).

Estimates generation loss from shaded fraction, hours shaded and bypass-diode mitigation.
Stdlib only. Run directly for a demo:  python3 solar_shadow_loss.py
"""
import math


def shadow_loss(annual_kwh, shaded_fraction, shaded_hours_fraction, bypass_mitigation=0.5):
    if annual_kwh <= 0 or not 0 <= shaded_fraction <= 1 or not 0 <= shaded_hours_fraction <= 1: raise ValueError("fractions must be 0-1")
    if not 0 <= bypass_mitigation <= 1: raise ValueError("mitigation 0-1")
    loss_frac = shaded_fraction*shaded_hours_fraction*(1-bypass_mitigation)
    return {"loss_percent": round(loss_frac*100,2), "loss_kwh": round(annual_kwh*loss_frac,1),
            "remaining_kwh": round(annual_kwh*(1-loss_frac),1)}


if __name__ == "__main__":
    print(shadow_loss(7500, 0.2, 0.25))
