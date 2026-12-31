"""Neutral Current Calculator (programme 100, code-for-maniacs).

Neutral current from unbalanced three-phase currents with phase angles (vector sum).
Stdlib only. Run directly for a demo:  python3 neutral_current_calculator.py
"""
import math


def neutral_current(ia, ib, ic):
    if min(ia, ib, ic) < 0: raise ValueError("currents cannot be negative")
    x = ia + ib*math.cos(math.radians(-120)) + ic*math.cos(math.radians(120))
    y = ib*math.sin(math.radians(-120)) + ic*math.sin(math.radians(120))
    neutral = math.hypot(x, y)
    avg = (ia+ib+ic)/3
    return {"neutral_a": round(neutral,2), "avg_phase_a": round(avg,2),
            "unbalance_percent": round(max(abs(ia-avg),abs(ib-avg),abs(ic-avg))/avg*100,1) if avg else 0}


if __name__ == "__main__":
    print(neutral_current(100, 80, 60))
