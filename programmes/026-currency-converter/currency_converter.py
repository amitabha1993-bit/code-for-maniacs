"""Currency Converter - original, stdlib only."""
rates={'USD':1.0,'INR':83.0,'EUR':0.92,'GBP':0.79}
def convert(amount,src,dst):
    return round(amount/rates[src]*rates[dst],2)
