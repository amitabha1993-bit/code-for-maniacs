from linear_regression import *

def test_main():
    m,b=fit([1,2,3],[2,4,6]);assert (m,b)==(2.0,0.0)
