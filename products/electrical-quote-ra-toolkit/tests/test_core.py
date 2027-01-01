import sys; sys.path.insert(0,"src")
from electrical_toolkit.core import *
def test_quote():
    q=Quote("A","P","2027-01-01","2027-01-01",[RateItem("Wire","m",100,50,0.6)])
    assert q.subtotal()==5000 and q.total()==5900
def test_reprice():
    items=reprice_copper([RateItem("Wire","m",100,50,0.6)],800,880)  # copper +10%, share .6 => +6%
    assert items[0].rate==53.0
def test_ra():
    r=ra_bill(100000,50,0,5,1,18); assert r["this_period"]==50000 and r["net_payable"]==56000
def test_cable():
    r=cable_check(3,230,30,2.5); assert r["current_a"]>14 and r["suggested_mcb_a_indicative"]==20
