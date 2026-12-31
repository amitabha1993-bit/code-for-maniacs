"""LED Retrofit Payback Calculator (programme 134, code-for-maniacs).

Saving and payback replacing conventional fittings with LED, incl. maintenance saving.
Stdlib only. Run directly for a demo:  python3 led_retrofit_payback.py
"""
import math


def led_retrofit(count, old_w, led_w, hours_per_day=10, rate=8.0, led_cost_each=450, days=300):
    if min(count, old_w, led_w) <= 0 or led_w >= old_w: raise ValueError("LED watts must be lower")
    saved_kwh = count*(old_w-led_w)/1000*hours_per_day*days
    saved = saved_kwh*rate; investment = count*led_cost_each
    return {"saved_kwh_year": round(saved_kwh,1), "saved_cost_year": round(saved,2),
            "investment": investment, "payback_years": round(investment/saved,2) if saved else None}


if __name__ == "__main__":
    print(led_retrofit(100, 72, 36))
