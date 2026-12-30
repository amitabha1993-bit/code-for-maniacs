from datetime import date
from amc_reminder import due
def test_main():
    r=due([{"name":"A","last_service":date(2026,10,15)}],date(2026,12,30))
    assert len(r)==1
