from gst_invoice import invoice
def test_main():
    r=invoice([{"qty":2,"rate":500}]); assert r["total"]==1180 and r["CGST"]==90
    assert invoice([{"qty":1,"rate":100}],same_state=False)["IGST"]==18
