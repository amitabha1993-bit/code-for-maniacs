from json_schema_validator import *

def test_main():
    assert validate({'a':1},['a','b'])==['missing:b']
