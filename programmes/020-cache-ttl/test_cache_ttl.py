from cache_ttl import *

def test_main():
    c=TTLCache();c.set('a',1);assert c.get('a')==1
