from rate_analysis import rate, amount
def test_rate(): assert rate(800,200,10,10)==1210
def test_amount(): assert amount(10,1210)==12100
