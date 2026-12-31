"""PBKDF2 Password Hashing. Salted PBKDF2-HMAC-SHA256 password hashes with verify and rehash detection."""
import base64,hashlib,hmac,os
def hash_password(password,iterations=120000,salt=None):
    if not password: raise ValueError("password required")
    salt=salt if salt is not None else os.urandom(16)
    digest=hashlib.pbkdf2_hmac("sha256",password.encode(),salt,iterations)
    enc=lambda b:base64.urlsafe_b64encode(b).decode().rstrip("=")
    return f"pbkdf2_sha256${iterations}${enc(salt)}${enc(digest)}"
def _dec(text): return base64.urlsafe_b64decode(text+"="*(-len(text)%4))
def verify_password(password,stored):
    try:
        scheme,iterations,salt,digest=stored.split("$")
        if scheme!="pbkdf2_sha256": return False
        candidate=hashlib.pbkdf2_hmac("sha256",password.encode(),_dec(salt),int(iterations))
        return hmac.compare_digest(candidate,_dec(digest))
    except Exception: return False
def needs_rehash(stored,min_iterations=120000):
    try: return int(stored.split("$")[1])<min_iterations
    except Exception: return True
