from pump import pump_kw, motor_kw
def test_pump(): assert pump_kw(36,10,1)==0.98
def test_motor(): assert motor_kw(10)==11.5
