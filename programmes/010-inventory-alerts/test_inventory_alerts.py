from inventory_alerts import *

def test_main():
    assert low_stock({'a':3,'b':9})==['a']
