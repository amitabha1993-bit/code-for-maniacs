from ups_sizing import ups_size
def test_main():
    r=ups_size(8,30); assert r["ups_kva"]==12.5 and r["battery_ah"]>20
