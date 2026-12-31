"""Solar ROI & Payback Calculator (programme 112, code-for-maniacs).

Simple payback, 25-year savings with tariff escalation and degradation, subsidy-aware.
Stdlib only. Run directly for a demo:  python3 solar_roi_payback.py
"""
import math


def solar_roi(cost, annual_kwh, rate=8.0, subsidy=0, escalation=0.03, degradation=0.007, years=25):
    if cost <= 0 or annual_kwh <= 0 or subsidy >= cost: raise ValueError("invalid input")
    net = cost-subsidy; cumulative, payback = 0.0, None
    for y in range(1, years+1):
        saving = annual_kwh*((1-degradation)**(y-1))*rate*((1+escalation)**(y-1))
        cumulative += saving
        if payback is None and cumulative >= net: payback = y
    return {"net_cost": net, "first_year_saving": round(annual_kwh*rate,2),
            "payback_years": payback, "lifetime_saving": round(cumulative,2),
            "net_gain": round(cumulative-net,2)}


if __name__ == "__main__":
    print(solar_roi(300000, 7500, subsidy=78000))
