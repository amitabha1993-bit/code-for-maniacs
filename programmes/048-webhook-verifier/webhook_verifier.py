"""Verify HMAC webhook signatures (Stripe/Razorpay style). Stdlib only."""
import hashlib,hmac
def sign(secret,payload):
    if isinstance(payload,str): payload=payload.encode()
    return hmac.new(secret.encode(),payload,hashlib.sha256).hexdigest()
def verify(secret,payload,signature):
    return hmac.compare_digest(sign(secret,payload),signature)
