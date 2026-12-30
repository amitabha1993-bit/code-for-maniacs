"""Check upstream breaker is bigger than downstream (selectivity basics)."""
def check(upstream_a,downstream_a):
    ratio=round(upstream_a/downstream_a,2) if downstream_a else 0
    return {"ratio":ratio,"selective":ratio>=1.6,
            "note":"good selectivity" if ratio>=1.6 else "risk: both may trip together"}
