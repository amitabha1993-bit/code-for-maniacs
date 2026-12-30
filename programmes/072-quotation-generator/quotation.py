"""Quotation with material, labour, GST and validity note."""
def quote(items,labour_pct=15,gst_pct=18):
    material=round(sum(i["qty"]*i["rate"] for i in items),2)
    labour=round(material*labour_pct/100,2); subtotal=material+labour
    gst=round(subtotal*gst_pct/100,2)
    return {"material":material,"labour":labour,"gst":gst,"total":round(subtotal+gst,2),
            "validity":"15 days","terms":"50% advance, balance on completion"}
