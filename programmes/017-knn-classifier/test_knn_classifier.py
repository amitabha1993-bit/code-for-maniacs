from knn_classifier import *

def test_main():
    assert knn([(0,0),(10,10)],['a','b'],(1,1))=='a'
