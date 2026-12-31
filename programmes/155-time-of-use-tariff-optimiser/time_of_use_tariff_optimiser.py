"""Time-of-Use Tariff Optimiser (programme 155, code-for-maniacs).

Compares flat vs ToU tariff for a load split and finds shiftable-load saving.
Stdlib only. Run directly for a demo:  python3 time_of_use_tariff_optimiser.py
"""
import math


def tou_compare(peak_kwh, offpeak_kwh, peak_rate, offpeak_rate, flat_rate, shiftable_percent=20):
    if min(peak_kwh, offpeak_kwh) < 0 or min(peak_rate, offpeak_rate, flat_rate) <= 0: raise ValueError("invalid input")
    tou = peak_kwh*peak_rate + offpeak_kwh*offpeak_rate
    flat = (peak_kwh+offpeak_kwh)*flat_rate
    shifted = peak_kwh*shiftable_percent/100
    tou_shifted = tou - shifted*(peak_rate-offpeak_rate)
    return {"tou_bill": round(tou,2), "flat_bill": round(flat,2),
            "tou_after_shifting": round(tou_shifted,2),
            "best": "ToU" if tou_shifted < flat else "flat"}


if __name__ == "__main__":
    print(tou_compare(4000, 8000, 10.5, 6.5, 8.2))
