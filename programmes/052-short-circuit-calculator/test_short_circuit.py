from short_circuit import fault_current
def test_main():
    r=fault_current(500,5); assert 13<r["fault_ka"]<14
