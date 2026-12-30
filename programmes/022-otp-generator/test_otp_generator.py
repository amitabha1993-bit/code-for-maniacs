from otp_generator import *

def test_main():
    assert len(make_otp())==6 and make_otp().isdigit()
