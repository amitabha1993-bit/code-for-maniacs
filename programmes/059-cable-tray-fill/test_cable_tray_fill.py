from cable_tray_fill import tray_fill
def test_main():
    assert tray_fill([(20,4)],300)["ok"]
    assert not tray_fill([(40,20)],150)["ok"]
