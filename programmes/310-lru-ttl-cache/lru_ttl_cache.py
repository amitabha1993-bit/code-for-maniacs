"""LRU Cache with TTL. Bounded LRU cache where entries also expire; hit/miss/eviction stats."""
from collections import OrderedDict
class LruTtlCache:
    def __init__(self,max_size=128,ttl=300):
        self.max_size=max_size; self.ttl=ttl; self._data=OrderedDict()
        self.hits=0; self.misses=0; self.evictions=0
    def get(self,key,now,default=None):
        entry=self._data.get(key)
        if entry is None or now-entry[1]>self.ttl:
            self.misses+=1; self._data.pop(key,None); return default
        self.hits+=1; self._data.move_to_end(key); return entry[0]
    def put(self,key,value,now):
        self._data[key]=(value,now); self._data.move_to_end(key)
        while len(self._data)>self.max_size:
            self._data.popitem(last=False); self.evictions+=1
    def stats(self):
        total=self.hits+self.misses
        return {"size":len(self._data),"hits":self.hits,"misses":self.misses,
                "hit_rate":round(self.hits/total,3) if total else 0,"evictions":self.evictions}
