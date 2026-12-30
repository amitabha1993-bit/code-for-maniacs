from invoice_extractor import extract
def test_main():
    r=extract("GSTIN 19ABCDE1234F1Z5 Invoice No: INV-7 Date 01/12/2026 Grand Total Rs 1,180.00")
    assert r["gstin"]=="19ABCDE1234F1Z5" and r["total"]==1180.0 and r["invoice"]=="INV-7"
