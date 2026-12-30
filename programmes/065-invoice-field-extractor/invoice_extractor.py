"""Pull GSTIN, invoice no, date and total from invoice text (OCR output)."""
import re
def extract(text):
    gst=re.search(r"\b\d{2}[A-Z]{5}\d{4}[A-Z][A-Z0-9]Z[A-Z0-9]\b",text)
    inv=re.search(r"(?:invoice|bill)\s*(?:no\.?|number)?\s*[:#]?\s*([A-Z0-9/-]+)",text,re.I)
    total=re.search(r"(?:grand\s*)?total[^0-9]*([0-9,]+\.?[0-9]*)",text,re.I)
    date=re.search(r"\b(\d{2}[/-]\d{2}[/-]\d{4})\b",text)
    return {"gstin":gst.group(0) if gst else None,"invoice":inv.group(1) if inv else None,
            "date":date.group(1) if date else None,
            "total":float(total.group(1).replace(",","")) if total else None}
