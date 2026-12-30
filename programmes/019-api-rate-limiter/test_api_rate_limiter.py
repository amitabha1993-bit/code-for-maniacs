from api_rate_limiter import *

def test_main():
    r=RateLimiter(2);assert r.allow() and r.allow() and not r.allow()
