from busbar import busbar_area, bar_size
def test_area(): assert busbar_area(600,1.2)==500
def test_bar(): assert bar_size(525,10)==55
