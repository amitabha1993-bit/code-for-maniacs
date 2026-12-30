"""GST invoice with CGST/SGST or IGST split. Stdlib only."""
def invoice(items,gst_rate=18,same_state=True):
    subtotal=round(sum(i["qty"]*i["rate"] for i in items),2)
    tax=round(subtotal*gst_rate/100,2)
    split={"CGST":round(tax/2,2),"SGST":round(tax-tax/2,2)} if same_state else {"IGST":tax}
    return {"subtotal":subtotal,**split,"total":round(subtotal+tax,2)}
