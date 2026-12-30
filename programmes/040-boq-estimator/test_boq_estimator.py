from boq_estimator import *

def test_main():
    lines,total=estimate([{'name':'Cable','qty':10,'rate':50},{'name':'MCB','qty':2,'rate':300}]); assert total==1100.0
