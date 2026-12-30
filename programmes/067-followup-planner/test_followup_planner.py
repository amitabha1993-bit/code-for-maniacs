from datetime import date
from followup_planner import plan
def test_main():
    p=plan("Rahul",date(2026,12,30)); assert len(p)==4 and p[1]["date"]=="2027-01-01"
