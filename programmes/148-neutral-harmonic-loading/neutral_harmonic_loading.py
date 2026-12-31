"""Neutral Harmonic Loading Checker (programme 148, code-for-maniacs).

Triplen harmonic neutral current (3rd, 9th...) added to fundamental unbalance; neutral sizing check.
Stdlib only. Run directly for a demo:  python3 neutral_harmonic_loading.py
"""
import math


def neutral_loading(phase_a, third_percent, ninth_percent=0, neutral_rating_a=None):
    if phase_a <= 0 or third_percent < 0 or ninth_percent < 0: raise ValueError("invalid input")
    triplen = 3*phase_a*math.sqrt((third_percent/100)**2 + (ninth_percent/100)**2)
    result = {"neutral_triplen_a": round(triplen,2),
              "neutral_to_phase_ratio": round(triplen/phase_a,3),
              "oversize_neutral": triplen > phase_a}
    if neutral_rating_a: result["within_rating"] = triplen <= neutral_rating_a
    return result


if __name__ == "__main__":
    print(neutral_loading(100, 33, 5, neutral_rating_a=120))
