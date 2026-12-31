"""Webhook Event Deduplication. Remember processed event ids with TTL; flag same-id different-payload conflicts."""
import hashlib,json
def fingerprint(payload):
    if not isinstance(payload,(str,bytes)):
        payload=json.dumps(payload,sort_keys=True,default=str)
    if isinstance(payload,str): payload=payload.encode()
    return hashlib.sha256(payload).hexdigest()
class EventDedupe:
    def __init__(self,ttl=86400): self.ttl=ttl; self._seen={}
    def check(self,event_id,payload,now):
        self._seen={k:v for k,v in self._seen.items() if now-v[1]<=self.ttl}
        digest=fingerprint(payload)
        if event_id in self._seen:
            return "duplicate" if self._seen[event_id][0]==digest else "conflict"
        self._seen[event_id]=(digest,now)
        return "new"
    def __len__(self): return len(self._seen)
