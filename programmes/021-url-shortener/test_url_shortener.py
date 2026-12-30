from url_shortener import *

def test_main():
    s=Shortener();k=s.shorten('https://x.com');assert s.expand(k)=='https://x.com'
