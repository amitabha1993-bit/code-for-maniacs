"""Refresh Token Rotation. Rotating refresh tokens with reuse detection that revokes the whole family."""
import hashlib,secrets
def _h(token): return hashlib.sha256(token.encode()).hexdigest()
class RefreshStore:
    def __init__(self): self._families={}; self._counter=0
    def issue(self,user):
        self._counter+=1; family=f"fam{self._counter}"
        token=secrets.token_urlsafe(24)
        self._families[family]={"user":user,"current":_h(token),"used":set(),"revoked":False}
        return family,token
    def rotate(self,family,token):
        record=self._families.get(family)
        if not record or record["revoked"]: raise ValueError("session revoked or unknown")
        digest=_h(token)
        if digest in record["used"]:
            record["revoked"]=True; raise ValueError("refresh token reuse detected; family revoked")
        if digest!=record["current"]: raise ValueError("invalid refresh token")
        record["used"].add(digest)
        new=secrets.token_urlsafe(24); record["current"]=_h(new)
        return new
    def revoke(self,family):
        if family in self._families: self._families[family]["revoked"]=True
