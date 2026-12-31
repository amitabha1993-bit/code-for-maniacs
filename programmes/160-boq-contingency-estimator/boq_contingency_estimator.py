"""BOQ Contingency & Escalation Estimator (programme 160, code-for-maniacs).

Project cost build-up: base + contingency + escalation + GST, with sensitivity range.
Stdlib only. Run directly for a demo:  python3 boq_contingency_estimator.py
"""
import math


def project_cost(base_cost, contingency_percent=5, escalation_percent=3, gst_percent=18):
    if base_cost <= 0 or min(contingency_percent, escalation_percent, gst_percent) < 0: raise ValueError("invalid input")
    contingency = base_cost*contingency_percent/100
    escalation = (base_cost+contingency)*escalation_percent/100
    subtotal = base_cost+contingency+escalation
    gst = subtotal*gst_percent/100
    return {"base": base_cost, "contingency": round(contingency,2),
            "escalation": round(escalation,2), "gst": round(gst,2),
            "grand_total": round(subtotal+gst,2)}


if __name__ == "__main__":
    print(project_cost(2500000))
