"""415 Quotation Comparison Scorer.

Weighted vendor-quotation scoring across price (normalised), delivery days, warranty and payment terms; ranks vendors.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def compare_quotations(quotes, weights=None):
    w = weights or {"price":50,"delivery":20,"warranty":15,"payment_terms":15}
    if sum(w.values()) != 100: raise ValueError("weights must sum to 100")
    min_price = min(q["price"] for q in quotes)
    min_days = min(q["delivery_days"] for q in quotes)
    max_warranty = max(q["warranty_months"] for q in quotes) or 1
    max_terms = max(q["payment_term_days"] for q in quotes) or 1
    scored = []
    for q in quotes:
        score = (w["price"]*min_price/q["price"] + w["delivery"]*min_days/q["delivery_days"]
                 + w["warranty"]*q["warranty_months"]/max_warranty
                 + w["payment_terms"]*q["payment_term_days"]/max_terms)
        scored.append({"vendor":q["vendor"],"price":q["price"],"score":round(score,2)})
    return sorted(scored, key=lambda x: x["score"], reverse=True)
