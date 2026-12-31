"""Tender Eligibility Checker (programme 164, code-for-maniacs).

Checks turnover, experience, licence and similar-work criteria against tender requirements.
Stdlib only. Run directly for a demo:  python3 tender_eligibility_checker.py
"""
import math


def eligibility(turnover, required_turnover, years_experience, required_years, has_licence, similar_works, required_similar=1):
    checks = {"turnover": turnover >= required_turnover,
              "experience": years_experience >= required_years,
              "licence": bool(has_licence),
              "similar_works": similar_works >= required_similar}
    return {"checks": checks, "eligible": all(checks.values()),
            "failed": [k for k, v in checks.items() if not v]}


if __name__ == "__main__":
    print(eligibility(8000000, 5000000, 6, 3, True, 2))
