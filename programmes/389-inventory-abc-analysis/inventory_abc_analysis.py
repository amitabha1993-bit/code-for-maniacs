"""389 Inventory ABC Analysis.

ABC classification by annual consumption value: A up to 80% cumulative value, B to 95%, C the rest.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def abc_analysis(items):
    if not items: return []
    ordered = sorted(items, key=lambda x: x["annual_value"], reverse=True)
    total = sum(x["annual_value"] for x in ordered)
    result, cumulative = [], 0.0
    for it in ordered:
        cumulative += it["annual_value"]
        cum_pct = cumulative/total*100 if total else 0
        cls = "A" if cum_pct <= 80 else "B" if cum_pct <= 95 else "C"
        result.append({"name":it["name"],"annual_value":it["annual_value"],
                       "value_pct":round(it["annual_value"]/total*100,2) if total else 0,
                       "cumulative_pct":round(cum_pct,2),"class":cls})
    return result
