"""404 Contribution Margin Analyser (Multi-Product).

Weighted contribution margin across a product mix, break-even revenue, and each product's contribution share.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def contribution_analysis(products, fixed_costs):
    total_revenue = sum(p["units"]*p["price"] for p in products)
    rows, total_contribution = [], 0.0
    for p in products:
        contrib = p["units"]*(p["price"]-p["variable_cost"]); total_contribution += contrib
        rows.append({"name":p["name"],"revenue":round(p["units"]*p["price"],2),
                     "contribution":round(contrib,2),
                     "cm_ratio_pct":round((p["price"]-p["variable_cost"])/p["price"]*100,2) if p["price"] else 0})
    cm_ratio = total_contribution/total_revenue if total_revenue else 0
    return {"products":rows,"total_revenue":round(total_revenue,2),
            "total_contribution":round(total_contribution,2),
            "weighted_cm_ratio_pct":round(cm_ratio*100,2),
            "break_even_revenue":round(fixed_costs/cm_ratio,2) if cm_ratio else None,
            "profit":round(total_contribution-fixed_costs,2)}
