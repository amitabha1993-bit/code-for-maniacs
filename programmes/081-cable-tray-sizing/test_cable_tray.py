from cable_tray import tray_width, standard_tray
def test_width(): assert tray_width([(25,4)],0)==100
def test_spare(): assert tray_width([(25,4)],0.2)==120
def test_standard(): assert standard_tray(120)==150
