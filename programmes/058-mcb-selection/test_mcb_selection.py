from mcb_selection import select_mcb
def test_main():
    assert select_mcb(12)=={"rating_a":16,"curve":"B"}
    assert select_mcb(12,"motor")["curve"]=="C"
