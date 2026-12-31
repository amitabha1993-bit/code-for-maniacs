from hvac import tons, kw_from_tons
def test_tons(): assert tons(1500)==10
def test_kw(): assert kw_from_tons(10)==35.17
