from expense_tracker import *

def test_main():
    assert total_by_category([('food',10),('food',5)])=={'food':15.0}
