from electricity_bill import *

def test_main():
    assert bill(50)==250 and bill(150)==850 and bill(300)==2200
