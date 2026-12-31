"""Harmonic Distortion Analyser (programme 146, code-for-maniacs).

THD and individual harmonic % from harmonic current spectrum vs IEEE 519 style limits.
Stdlib only. Run directly for a demo:  python3 harmonic_distortion_analyser.py
"""
import math


def harmonic_analysis(fundamental_a, harmonics):
    """harmonics: dict order->amps, e.g. {3:12,5:20,7:9}."""
    if fundamental_a <= 0 or not harmonics or any(v < 0 for v in harmonics.values()): raise ValueError("invalid input")
    thd = math.sqrt(sum(v*v for v in harmonics.values()))/fundamental_a*100
    rows = {h: round(v/fundamental_a*100,2) for h, v in sorted(harmonics.items())}
    rms = math.sqrt(fundamental_a**2 + sum(v*v for v in harmonics.values()))
    return {"thd_percent": round(thd,2), "individual_percent": rows, "rms_current_a": round(rms,2),
            "status": "within 8% TDD guide" if thd <= 8 else "filtering advised"}


if __name__ == "__main__":
    print(harmonic_analysis(100, {3:15,5:20,7:11}))
