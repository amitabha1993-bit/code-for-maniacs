from transformer_loading import *

def test_main():
    assert loading_pct(400,500)==80.0 and status(110)=='overloaded'
