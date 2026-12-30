"""GST Calculator - original, stdlib only."""
def gst(amount,rate_pct=18):
    tax=round(amount*rate_pct/100,2)
    return {'base':amount,'tax':tax,'total':round(amount+tax,2)}
