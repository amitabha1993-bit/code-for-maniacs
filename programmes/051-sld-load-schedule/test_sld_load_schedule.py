from sld_load_schedule import schedule
def test_main():
    r=schedule([{"name":"Light","kw":10},{"name":"AC","kw":15}])
    assert r["connected_kw"]==25 and r["demand_kw"]==20.0 and r["current_a"]>30
