from ups import ups_kva, battery_ah
def test_kva(): assert ups_kva(9,0.9,0)==10
def test_ah(): assert battery_ah(9,1,100,0.9)==100
