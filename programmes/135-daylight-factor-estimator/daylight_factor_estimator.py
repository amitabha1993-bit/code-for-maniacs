"""Daylight Factor Estimator (programme 135, code-for-maniacs).

Average daylight factor from window area, transmittance, room area and sky angle (BRE simplified).
Stdlib only. Run directly for a demo:  python3 daylight_factor_estimator.py
"""
import math


def daylight_factor(window_m2, room_floor_m2, transmittance=0.7, sky_angle=65, reflectance_factor=0.5):
    if min(window_m2, room_floor_m2) <= 0 or not 0 < transmittance <= 1: raise ValueError("invalid input")
    df = transmittance*window_m2*sky_angle/(room_floor_m2*(1-reflectance_factor**2))/10
    rating = "good" if df >= 2 else "adequate" if df >= 1 else "poor - artificial light needed"
    return {"daylight_factor_percent": round(df,2), "rating": rating}


if __name__ == "__main__":
    print(daylight_factor(6, 30))
