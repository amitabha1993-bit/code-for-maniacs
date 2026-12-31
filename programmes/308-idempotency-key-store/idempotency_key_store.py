"""Idempotency Key Store. Safe POST retries: replay stored responses, reject key reuse with new payloads."""
import hashlib,json
def _fingerprint(payload):
    return hashlib.sha256(json.dumps(payload,sort_keys=True,default=str).encode()).hexdigest()
class IdempotencyStore:
    def __init__(self,ttl=86400): self.ttl=ttl; self._records={}
    def begin(self,key,payload,now):
        record=self._records.get(key)
        if record and now-record["created"]>self.ttl:
            del self._records[key]; record=None
        if record is None:
            self._records[key]={"fingerprint":_fingerprint(payload),"created":now,"response":None}
            return "proceed",None
        if record["fingerprint"]!=_fingerprint(payload): return "conflict",None
        if record["response"] is None: return "in_progress",None
        return "replay",record["response"]
    def complete(self,key,response):
        if key not in self._records: raise KeyError(key)
        self._records[key]["response"]=response
