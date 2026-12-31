"""Switchgear Maintenance Due Checker (programme 169, code-for-maniacs).

Due status from operations count and months since last maintenance vs limits.
Stdlib only. Run directly for a demo:  python3 switchgear_maintenance_due.py
"""
import math


def maintenance_due(operations, months_since, ops_limit=10000, months_limit=12):
    if min(operations, months_since, ops_limit, months_limit) < 0 or ops_limit == 0: raise ValueError("invalid input")
    ops_pct = operations/ops_limit*100; time_pct = months_since/months_limit*100
    worst = max(ops_pct, time_pct)
    return {"operations_percent": round(ops_pct,1), "time_percent": round(time_pct,1),
            "due": worst >= 100, "due_soon": 80 <= worst < 100,
            "reason": "operations" if ops_pct >= time_pct else "time"}


if __name__ == "__main__":
    print(maintenance_due(8500, 9))
