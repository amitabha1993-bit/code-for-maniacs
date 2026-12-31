from lux import fixtures_needed, achieved_lux
def test_n(): assert fixtures_needed(50,300,4000)==7
def test_lux(): assert achieved_lux(7,4000,50)==313.6
