"""Dependency Injection Container. Register factories as singleton or transient, override for tests, detect missing services."""
class Container:
    def __init__(self): self._factories={}; self._singletons={}; self._cache={}
    def register(self,name,factory,singleton=False):
        if not callable(factory): raise TypeError("factory must be callable")
        self._factories[name]=factory; self._singletons[name]=singleton; self._cache.pop(name,None)
    def override(self,name,value):
        self._factories[name]=lambda c:value; self._singletons[name]=True; self._cache[name]=value
    def resolve(self,name):
        if name not in self._factories: raise KeyError(f"unknown service: {name}")
        if self._singletons[name] and name in self._cache: return self._cache[name]
        value=self._factories[name](self)
        if self._singletons[name]: self._cache[name]=value
        return value
    def has(self,name): return name in self._factories
    def names(self): return sorted(self._factories)
