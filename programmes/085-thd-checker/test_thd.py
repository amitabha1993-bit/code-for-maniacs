from thd import thd_percent, verdict
def test_thd(): assert thd_percent({1:100,5:3,7:4})==5.0
def test_verdict(): assert verdict(5)=="PASS" and "FAIL" in verdict(6)
