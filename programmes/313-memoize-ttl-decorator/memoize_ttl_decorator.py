"""Memoize with TTL Decorator. Function memoization with expiry, injectable clock and cache statistics."""
import functools,time
def memoize_ttl(ttl=60,clock=time.monotonic):
    def decorator(fn):
        cache={}; stats={"hits":0,"misses":0}
        @functools.wraps(fn)
        def wrapper(*args,**kwargs):
            key=(args,tuple(sorted(kwargs.items()))); now=clock()
            if key in cache and now-cache[key][1]<=ttl:
                stats["hits"]+=1; return cache[key][0]
            stats["misses"]+=1; value=fn(*args,**kwargs)
            cache[key]=(value,now); return value
        wrapper.cache_stats=lambda:dict(stats,size=len(cache))
        wrapper.cache_clear=lambda:cache.clear()
        return wrapper
    return decorator
