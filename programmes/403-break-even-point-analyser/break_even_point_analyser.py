"""403 Break-Even Point Analyser.

Break-even units and revenue from fixed costs and contribution per unit, plus margin of safety at a planned volume.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def break_even(fixed_costs, price_per_unit, variable_cost_per_unit, planned_units=None):
    contribution = price_per_unit-variable_cost_per_unit
    if contribution <= 0: raise ValueError("price must exceed variable cost")
    units = fixed_costs/contribution
    result = {"contribution_per_unit":round(contribution,2),
              "break_even_units":round(units,2),
              "break_even_revenue":round(units*price_per_unit,2)}
    if planned_units is not None:
        result["margin_of_safety_pct"] = round((planned_units-units)/planned_units*100,2) if planned_units else None
        result["profit_at_planned"] = round(planned_units*contribution-fixed_costs,2)
    return result
