from circuit_breaker import CircuitBreaker
def test_main():
    cb=CircuitBreaker(fail_max=2)
    assert cb.call(lambda:42)==42
    for _ in range(2):
        try: cb.call(lambda:1/0)
        except ZeroDivisionError: pass
    try: cb.call(lambda:1); assert False
    except RuntimeError: pass
