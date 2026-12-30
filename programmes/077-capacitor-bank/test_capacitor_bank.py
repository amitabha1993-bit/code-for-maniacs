from capacitor_bank import kvar,steps
def test_main():
    k=kvar(100,0.8); assert 50<k<60 and steps(k)==6
