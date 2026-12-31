"""Diversity Factor Calculator (programme 092, code-for-maniacs).

Diversity factor = sum of individual max demands / coincident max demand; also returns coincidence factor.
Stdlib only. Run directly for a demo:  python3 diversity_factor_calculator.py
"""
import math


def diversity(individual_max_kw, coincident_max_kw):
    if not individual_max_kw or coincident_max_kw <= 0: raise ValueError("positive demands required")
    if any(v < 0 for v in individual_max_kw): raise ValueError("negative demand")
    total = sum(individual_max_kw)
    if coincident_max_kw > total: raise ValueError("coincident cannot exceed sum of maxima")
    df = total / coincident_max_kw
    return {"sum_individual_kw": round(total,3), "coincident_kw": coincident_max_kw,
            "diversity_factor": round(df,4), "coincidence_factor": round(1/df,4),
            "saving_kw": round(total-coincident_max_kw,3)}


if __name__ == "__main__":
    print(diversity([50,40,30], 90))
