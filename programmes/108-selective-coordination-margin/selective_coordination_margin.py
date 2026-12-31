"""Selective Coordination Margin Checker (programme 108, code-for-maniacs).

Checks upstream/downstream breaker ratio and time margin for selectivity.
Stdlib only. Run directly for a demo:  python3 selective_coordination_margin.py
"""
import math


def coordination(upstream_a, downstream_a, upstream_trip_s, downstream_trip_s):
    if min(upstream_a, downstream_a, upstream_trip_s, downstream_trip_s) <= 0: raise ValueError("positive values required")
    ratio = upstream_a/downstream_a
    margin = upstream_trip_s - downstream_trip_s
    return {"current_ratio": round(ratio,2), "time_margin_s": round(margin,3),
            "selective": ratio >= 1.6 and margin >= 0.1,
            "advice": "ok" if ratio >= 1.6 and margin >= 0.1 else "increase ratio or time grading"}


if __name__ == "__main__":
    print(coordination(250, 100, 0.4, 0.1))
