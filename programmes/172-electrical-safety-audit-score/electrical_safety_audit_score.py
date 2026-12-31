"""Electrical Safety Audit Score (programme 172, code-for-maniacs).

Weighted audit score from checklist answers, grade and priority actions.
Stdlib only. Run directly for a demo:  python3 electrical_safety_audit_score.py
"""
import math


def audit_score(checklist):
    """checklist: list of (item, weight, passed_bool)."""
    if not checklist or any(w <= 0 for _, w, _ in checklist): raise ValueError("invalid checklist")
    total = sum(w for _, w, _ in checklist)
    scored = sum(w for _, w, ok in checklist if ok)
    pct = scored/total*100
    grade = "A" if pct >= 90 else "B" if pct >= 75 else "C" if pct >= 60 else "D - urgent action"
    return {"score_percent": round(pct,1), "grade": grade,
            "failed_items": [name for name, _, ok in checklist if not ok]}


if __name__ == "__main__":
    print(audit_score([('Earthing',20,True),('RCD protection',20,True),('Labelling',10,False),('Fire extinguisher',10,True)]))
