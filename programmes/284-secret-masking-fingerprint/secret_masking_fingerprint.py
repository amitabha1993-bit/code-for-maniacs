"""Secret Masking and Fingerprints. Mask secrets for display, fingerprint them for logs, compare in constant time."""
import hashlib,hmac
def mask(value,keep_start=4,keep_end=2):
    if not value: return ""
    if len(value)<=keep_start+keep_end: return "*"*len(value)
    return value[:keep_start]+"*"*max(4,len(value)-keep_start-keep_end)+value[-keep_end:]
def fingerprint(value,length=12):
    return hashlib.sha256(value.encode()).hexdigest()[:length]
def safe_equal(a,b):
    if a is None or b is None: return False
    return hmac.compare_digest(str(a),str(b))
def describe_secret(name,value):
    return {"name":name,"masked":mask(value),"fingerprint":fingerprint(value) if value else None,"length":len(value or "")}
