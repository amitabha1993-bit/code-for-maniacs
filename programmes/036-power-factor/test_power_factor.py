from power_factor import *

def test_main():
    assert power_factor(80,100)==0.8 and kvar(100,1.0)==0.0
