from phase_balance import imbalance_percent, verdict
def test_bal(): assert imbalance_percent(30,30,30)==0
def test_imb(): assert imbalance_percent(40,35,30)==14.29
