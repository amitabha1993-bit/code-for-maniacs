from lux_calculator import fittings
def test_main():
    assert fittings(100,300,4000)["fittings"]==16
