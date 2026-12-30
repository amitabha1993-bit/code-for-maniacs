from gstr2b_matcher import match
def test_main():
    r=match([{"gstin":"G1","invoice":"1","tax":180},{"gstin":"G2","invoice":"2","tax":90}],
            [{"gstin":"G1","invoice":"1","tax":180}])
    assert len(r["matched"])==1 and len(r["missing_in_2b"])==1
