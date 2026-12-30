from cable_schedule import schedule
def test_main():
    r=schedule([{"from":"Panel","to":"Motor","length_m":50,"current_a":20,"size_sqmm":10,"voltage":415}])
    assert r[0]["ok"] and r[0]["drop_pct"]<1
