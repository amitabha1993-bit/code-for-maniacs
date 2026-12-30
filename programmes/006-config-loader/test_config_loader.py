from config_loader import *

def test_main():
    assert load_config('A=1\n#x\nB=2')=={'A':'1','B':'2'}
