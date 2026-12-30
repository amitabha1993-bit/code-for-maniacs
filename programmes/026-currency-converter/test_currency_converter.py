from currency_converter import *

def test_main():
    assert convert(83,'INR','USD')==1.0 and convert(1,'USD','INR')==83.0
