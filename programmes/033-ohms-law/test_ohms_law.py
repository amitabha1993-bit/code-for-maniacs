from ohms_law import *

def test_main():
    assert voltage(2,6)==12 and current(12,6)==2 and power(12,2)==24
