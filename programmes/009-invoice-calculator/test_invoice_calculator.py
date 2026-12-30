from invoice_calculator import *

def test_main():
    assert invoice_total([(2,100)],0.18)==236.0
