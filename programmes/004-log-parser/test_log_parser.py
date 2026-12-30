from log_parser import *

def test_main():
    assert parse_log(['ERROR x','INFO y','ERROR z'])=={'ERROR':2,'INFO':1}
