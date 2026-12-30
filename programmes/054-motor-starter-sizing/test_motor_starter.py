from motor_starter import size_motor
def test_main():
    r=size_motor(10); assert r["starter"]=="DOL" and 13<r["fla"]<15
    assert size_motor(30)["starter"]=="Star-Delta"
