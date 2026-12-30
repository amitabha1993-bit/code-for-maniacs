from breaker_coordination import check
def test_main():
    assert check(100,32)["selective"] and not check(40,32)["selective"]
