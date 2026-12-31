"""Webhook Signer with Timestamp. Stripe-style t=,v1= webhook signatures with replay-window verification."""
import hashlib,hmac
def _sign(secret,timestamp,payload):
    if isinstance(payload,str): payload=payload.encode()
    return hmac.new(secret.encode(),f"{timestamp}.".encode()+payload,hashlib.sha256).hexdigest()
def sign_webhook(secret,payload,now):
    timestamp=int(now)
    return f"t={timestamp},v1={_sign(secret,timestamp,payload)}"
def verify_webhook(secret,payload,header,now,tolerance=300):
    fields={}
    for part in (header or "").split(","):
        if "=" in part:
            key,value=part.split("=",1); fields[key.strip()]=value.strip()
    if "t" not in fields or "v1" not in fields: raise ValueError("malformed signature header")
    timestamp=int(fields["t"])
    if abs(now-timestamp)>tolerance: raise ValueError("timestamp outside tolerance (possible replay)")
    if not hmac.compare_digest(_sign(secret,timestamp,payload),fields["v1"]):
        raise ValueError("signature mismatch")
    return True
