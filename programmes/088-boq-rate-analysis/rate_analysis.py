def rate(material, labour, overhead_pct=10, profit_pct=10):
    base=material+labour
    return round(base*(1+overhead_pct/100)*(1+profit_pct/100),2)
def amount(qty, unit_rate): return round(qty*unit_rate,2)
if __name__=="__main__":
    r=rate(800,200); print(r, amount(50,r))
