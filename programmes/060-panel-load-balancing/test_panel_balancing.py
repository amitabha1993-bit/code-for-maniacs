from panel_balancing import balance
def test_main():
    r=balance([("AC",3),("Light",2),("Fan",1),("Pump",2)])
    assert sum(r["totals_kw"].values())==8 and max(r["totals_kw"].values())<=3
