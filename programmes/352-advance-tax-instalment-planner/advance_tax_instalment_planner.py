"""352 Advance Tax Instalment Planner.

Splits estimated annual tax into the illustrative 15%/45%/75%/100% cumulative advance-tax instalments and shows balance due at each stage.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
INSTALMENTS = [("15 Jun",15),("15 Sep",45),("15 Dec",75),("15 Mar",100)]  # illustrative cumulative %
def advance_tax_plan(estimated_tax, already_paid=0):
    if estimated_tax < 0: raise ValueError("estimated_tax >= 0")
    plan, prev_cum = [], 0.0
    for due, cum_pct in INSTALMENTS:
        cum_due = round(estimated_tax * cum_pct/100, 2)
        plan.append({"due":due,"cumulative_pct":cum_pct,"cumulative_due":cum_due,
                     "instalment":round(cum_due-prev_cum,2),
                     "balance_after_paid":round(max(0,cum_due-already_paid),2)})
        prev_cum = cum_due
    return plan
