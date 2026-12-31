"""Tender Bid Comparison (L1 Finder) (programme 162, code-for-maniacs).

Ranks bids, flags abnormally low/high vs estimate, finds L1 and spread.
Stdlib only. Run directly for a demo:  python3 tender_bid_comparison.py
"""
import math


def compare_bids(bids, estimate):
    """bids: dict bidder->amount."""
    if len(bids) < 2 or estimate <= 0 or any(v <= 0 for v in bids.values()): raise ValueError("need 2+ valid bids")
    ranked = sorted(bids.items(), key=lambda kv: kv[1])
    rows = [{"bidder": n, "amount": a, "vs_estimate_percent": round((a-estimate)/estimate*100,2),
             "flag": "abnormally low" if a < estimate*0.8 else "high" if a > estimate*1.2 else "normal"}
            for n, a in ranked]
    return {"ranking": rows, "l1": ranked[0][0], "l1_amount": ranked[0][1],
            "spread_percent": round((ranked[-1][1]-ranked[0][1])/ranked[0][1]*100,2)}


if __name__ == "__main__":
    print(compare_bids({'A':980000,'B':1050000,'C':920000}, 1000000))
