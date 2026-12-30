from gst_calculator import *

def test_main():
    assert gst(1000)=={'base':1000,'tax':180.0,'total':1180.0}
