from energy_audit import audit
def test_main():
    r=audit(10,10,8); assert r["units"]==3000 and r["monthly_saving"]==4800
