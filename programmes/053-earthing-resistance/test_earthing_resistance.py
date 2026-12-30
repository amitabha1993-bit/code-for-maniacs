from earthing_resistance import rod_resistance,rods_needed
def test_main():
    assert rod_resistance(100)>20 and rods_needed(5,100)>=5
