"""RCD Trip Checker (programme 103, code-for-maniacs).

Checks RCD rating vs earth electrode resistance: RA x I-delta-n <= 50 V touch voltage rule.
Stdlib only. Run directly for a demo:  python3 rcd_trip_checker.py
"""
import math


def check_rcd(rcd_ma, earth_ohm, circuit="socket"):
    if rcd_ma <= 0 or earth_ohm < 0: raise ValueError("invalid input")
    touch = earth_ohm * rcd_ma/1000
    recommended = 30 if circuit in ("socket","bathroom","outdoor") else 100 if circuit=="distribution" else 300
    return {"touch_voltage_v": round(touch,1), "limit_v": 50, "ok": touch <= 50,
            "recommended_ma": recommended, "rating_suitable": rcd_ma <= recommended}


if __name__ == "__main__":
    print(check_rcd(30, 120))
