"""Invoice Calculator - original, stdlib only."""
def invoice_total(items, tax=0.18):
 sub=sum(q*p for q,p in items);return round(sub*(1+tax),2)

if __name__=="__main__":
    print("Invoice Calculator ready")
