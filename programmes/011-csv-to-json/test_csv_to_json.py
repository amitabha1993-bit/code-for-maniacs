from csv_to_json import *

def test_main():
    assert '"a": "1"' in csv_to_json('a\n1')
