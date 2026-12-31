"""357 Capital Gains Tax Estimator.

Illustrative capital-gains tax by asset and holding period, with an annual exemption for equity LTCG and loss carry-forward note.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def capital_gains_tax(gain, asset_type, holding_months):
    # illustrative: equity LTCG 12.5% above 1.25L, equity STCG 20%, property LTCG 12.5%, other slab-proxy 30%
    if asset_type == "equity":
        long_term = holding_months > 12
        taxable = max(0, gain-125000) if long_term else max(0, gain)
        rate = 12.5 if long_term else 20.0
    elif asset_type == "property":
        long_term = holding_months > 24; taxable = max(0, gain); rate = 12.5 if long_term else 30.0
    else:
        long_term = holding_months > 36; taxable = max(0, gain); rate = 12.5 if long_term else 30.0
    return {"gain":gain,"long_term":long_term,"taxable_gain":taxable,"rate_pct":rate,
            "tax":round(taxable*rate/100,2),"loss_to_carry_forward":round(-gain,2) if gain<0 else 0.0}
