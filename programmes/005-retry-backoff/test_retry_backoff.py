from retry_backoff import *

def test_main():
    calls=[0]
    def f():
     calls[0]+=1
     if calls[0]<3: raise ValueError('x')
     return 'ok'
    assert retry(f)=='ok'
