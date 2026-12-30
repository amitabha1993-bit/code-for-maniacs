"""BOQ Estimator - original, stdlib only."""
def estimate(items):
    lines=[{**i,'amount':round(i['qty']*i['rate'],2)} for i in items]
    return lines,round(sum(l['amount'] for l in lines),2)
