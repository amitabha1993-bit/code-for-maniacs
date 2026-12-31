"""401 Bulk Pricing Tier Engine.

Quantity-tier pricing: finds the applicable slab, unit and total price, and how many more units unlock the next tier.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def tier_price(tiers, qty):
    # tiers: list of (min_qty, unit_price), any order
    ordered = sorted(tiers)
    applicable = [t for t in ordered if qty >= t[0]]
    if not applicable: raise ValueError("qty below minimum tier")
    min_qty, unit = applicable[-1]
    next_tier = next((t for t in ordered if t[0] > qty), None)
    return {"qty":qty,"unit_price":unit,"total":round(unit*qty,2),
            "next_tier_at":next_tier[0] if next_tier else None,
            "units_to_next_tier":(next_tier[0]-qty) if next_tier else None,
            "next_tier_unit_price":next_tier[1] if next_tier else None}
