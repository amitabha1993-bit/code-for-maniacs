"""Solar Generation Yield Estimator (programme 111, code-for-maniacs).

Daily/monthly/annual generation from kWp, peak sun hours and performance ratio.
Stdlib only. Run directly for a demo:  python3 solar_generation_yield.py
"""
import math


def generation(kwp, sun_hours=4.5, performance_ratio=0.78):
    if kwp <= 0 or sun_hours <= 0 or not 0 < performance_ratio <= 1: raise ValueError("invalid input")
    daily = kwp*sun_hours*performance_ratio
    return {"daily_kwh": round(daily,2), "monthly_kwh": round(daily*30,1),
            "annual_kwh": round(daily*365,0), "specific_yield_kwh_per_kwp": round(daily*365/kwp)}


if __name__ == "__main__":
    print(generation(5))
