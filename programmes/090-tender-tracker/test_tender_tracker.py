from datetime import date
from tender_tracker import days_left, status
def test_days(): assert days_left(date(2027,1,10),date(2027,1,1))==9
def test_status(): assert status(date(2027,1,2),date(2027,1,1))=="URGENT"
