"""Tender Price Escalation (PVC Formula) (programme 163, code-for-maniacs).

Price variation adjustment from material/labour indices (standard PVC formula).
Stdlib only. Run directly for a demo:  python3 tender_price_escalation.py
"""
import math


def price_variation(base_value, indices):
    """indices: list of (weight_percent, base_index, current_index); fixed weight = rest."""
    if base_value <= 0 or not indices: raise ValueError("invalid input")
    total_weight = sum(w for w, _, _ in indices)
    if total_weight > 100: raise ValueError("weights exceed 100%")
    factor = (100-total_weight)/100
    for w, base_idx, cur_idx in indices:
        if base_idx <= 0: raise ValueError("bad index")
        factor += (w/100)*(cur_idx/base_idx)
    adjusted = base_value*factor
    return {"adjustment_factor": round(factor,4), "adjusted_value": round(adjusted,2),
            "variation_amount": round(adjusted-base_value,2)}


if __name__ == "__main__":
    print(price_variation(1000000, [(60,120,132),(25,110,121)]))
