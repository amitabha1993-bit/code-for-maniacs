from loan_emi import *

def test_main():
    assert emi(12000,0,12)==1000.0 and emi(100000,12,12)>8884
