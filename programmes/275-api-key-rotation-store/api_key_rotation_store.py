"""API Key Rotation Store. Hashed API keys with prefixes, rotation grace periods and revocation. Demo keys only."""
import hashlib,hmac,secrets
def _hash(key): return hashlib.sha256(key.encode()).hexdigest()
class ApiKeyStore:
    def __init__(self): self._keys={}  # prefix -> record
    def create(self,owner,now,prefix="sk_demo"):
        raw=f"{prefix}_{secrets.token_urlsafe(24)}"
        self._keys[raw[:12]]={"owner":owner,"hash":_hash(raw),"created":now,"expires":None,"revoked":False}
        return raw
    def verify(self,key,now):
        record=self._keys.get(key[:12])
        if not record or record["revoked"]: return None
        if record["expires"] is not None and now>record["expires"]: return None
        return record["owner"] if hmac.compare_digest(record["hash"],_hash(key)) else None
    def rotate(self,key,now,grace_seconds=3600):
        owner=self.verify(key,now)
        if owner is None: raise ValueError("cannot rotate invalid key")
        self._keys[key[:12]]["expires"]=now+grace_seconds
        return self.create(owner,now)
    def revoke(self,key):
        if key[:12] in self._keys: self._keys[key[:12]]["revoked"]=True; return True
        return False
