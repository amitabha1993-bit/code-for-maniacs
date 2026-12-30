from sqlite_etl_loader import *

def test_main():
    assert load_rows(':memory:',[(1,'a'),(2,'b')])==2
