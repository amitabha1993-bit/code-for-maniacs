from age_calculator import *

def test_main():
    from datetime import date
    assert age(date(2000,6,15),date(2026,6,14))==25 and age(date(2000,6,15),date(2026,6,15))==26
