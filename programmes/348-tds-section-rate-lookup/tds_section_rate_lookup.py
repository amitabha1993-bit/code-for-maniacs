"""348 TDS Section Rate Lookup.

Illustrative TDS rate lookup by section and payee type (194C contractor, 194J professional, 194I rent, 194H commission, 194A interest, 194Q goods).

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
RATES = {"194C":{"individual":1.0,"company":2.0}, "194J":{"individual":10.0,"company":10.0},
         "194I":{"individual":10.0,"company":10.0}, "194H":{"individual":5.0,"company":5.0},
         "194A":{"individual":10.0,"company":10.0}, "194Q":{"individual":0.1,"company":0.1}}  # illustrative
def tds_amount(section, payee_type, amount):
    if section not in RATES: raise ValueError("unknown section")
    rate = RATES[section].get(payee_type)
    if rate is None: raise ValueError("payee_type must be individual/company")
    tds = round(amount * rate/100, 2)
    return {"section":section,"rate_pct":rate,"tds":tds,"net_payable":round(amount-tds,2)}
