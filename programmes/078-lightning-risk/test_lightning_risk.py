from lightning_risk import risk
def test_main():
    assert risk(30,2000,50,"hospital")["level"]=="high"
    assert risk(5,200,10)["level"]=="low"
