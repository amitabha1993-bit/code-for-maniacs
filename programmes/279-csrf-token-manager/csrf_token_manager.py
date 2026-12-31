"""CSRF Token Manager. Session-bound CSRF tokens with double-submit comparison and rotation."""
import hashlib,hmac,secrets
class CsrfManager:
    def __init__(self,secret): self._secret=secret.encode(); self._generation={}
    def issue(self,session_id):
        generation=self._generation.get(session_id,0)
        nonce=secrets.token_urlsafe(16)
        mac=hmac.new(self._secret,f"{session_id}:{generation}:{nonce}".encode(),hashlib.sha256).hexdigest()[:32]
        return f"{generation}.{nonce}.{mac}"
    def validate(self,session_id,token):
        try: generation,nonce,mac=token.split(".",2); generation=int(generation)
        except (ValueError,AttributeError): return False
        if generation!=self._generation.get(session_id,0): return False
        expected=hmac.new(self._secret,f"{session_id}:{generation}:{nonce}".encode(),hashlib.sha256).hexdigest()[:32]
        return hmac.compare_digest(expected,mac)
    def rotate(self,session_id): self._generation[session_id]=self._generation.get(session_id,0)+1
def double_submit_ok(cookie_token,form_token):
    return bool(cookie_token) and bool(form_token) and hmac.compare_digest(cookie_token,form_token)
