from db_schedule import db_schedule
def test_main():
    r=db_schedule([{"name":"Light","kw":1.5},{"name":"AC","kw":3}],12)
    assert r["spare_ways"]==10 and r["total_kw"]==4.5
