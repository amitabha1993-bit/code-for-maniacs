"""Transformer Oil Test Checker (programme 168, code-for-maniacs).

BDV, moisture and acidity limits by voltage class for transformer oil health.
Stdlib only. Run directly for a demo:  python3 transformer_oil_test_checker.py
"""
import math


def oil_check(bdv_kv, moisture_ppm, acidity_mg_koh, voltage_kv=11):
    if min(bdv_kv, moisture_ppm, acidity_mg_koh) < 0 or voltage_kv <= 0: raise ValueError("invalid input")
    bdv_min = 40 if voltage_kv <= 11 else 50 if voltage_kv <= 33 else 60
    checks = {"bdv_ok": bdv_kv >= bdv_min, "moisture_ok": moisture_ppm <= 25,
              "acidity_ok": acidity_mg_koh <= 0.2}
    return {"checks": checks, "bdv_minimum_kv": bdv_min, "healthy": all(checks.values()),
            "action": "continue in service" if all(checks.values()) else "filtration / further DGA advised"}


if __name__ == "__main__":
    print(oil_check(55, 18, 0.08))
