from price_monitor import changes
def test_main():
    r=changes({"cable":100,"mcb":50},{"cable":112,"mcb":51})
    assert len(r)==1 and r[0]["change_pct"]==12.0
