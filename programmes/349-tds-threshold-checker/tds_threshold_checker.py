"""349 TDS Threshold Checker.

Checks whether a payment crosses illustrative per-transaction / annual TDS thresholds for common sections, considering cumulative payments.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
THRESHOLDS = {"194C":(30000,100000), "194J":(30000,30000), "194I":(240000,240000),
              "194H":(15000,15000), "194A":(5000,5000)}  # (single, annual) illustrative
def tds_applicable(section, amount, cumulative_before=0):
    if section not in THRESHOLDS: raise ValueError("unknown section")
    single, annual = THRESHOLDS[section]
    applies = amount > single or (cumulative_before + amount) > annual
    return {"section":section,"applicable":applies,"single_threshold":single,
            "annual_threshold":annual,"cumulative_after":cumulative_before+amount}
