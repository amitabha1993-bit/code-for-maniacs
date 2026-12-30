from email_validator import *

def test_main():
    assert valid_email('a@b.com') and not valid_email('a@b')
