"""370 Lumpsum vs SIP Comparator.

Compares investing a lump sum today vs spreading the same total as a SIP over the period, at the same assumed return.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def compare_lumpsum_sip(total_amount, annual_return_pct, years):
    r = annual_return_pct/1200; n = int(years*12)
    lumpsum_fv = total_amount*(1+r)**n
    monthly = total_amount/n
    sip_fv = monthly*n if r==0 else monthly*((1+r)**n-1)/r
    return {"lumpsum_future_value":round(lumpsum_fv,2),"sip_future_value":round(sip_fv,2),
            "monthly_sip":round(monthly,2),
            "better":"lumpsum" if lumpsum_fv>=sip_fv else "sip",
            "difference":round(abs(lumpsum_fv-sip_fv),2)}
