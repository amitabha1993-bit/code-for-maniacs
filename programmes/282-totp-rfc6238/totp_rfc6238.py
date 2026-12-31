"""TOTP Authenticator Codes. RFC 6238 time-based one-time codes from a base32 secret, with drift window."""
import base64,hashlib,hmac,struct
def _hotp(secret_bytes,counter,digits=6):
    digest=hmac.new(secret_bytes,struct.pack(">Q",counter),hashlib.sha1).digest()
    offset=digest[-1]&0x0F
    code=struct.unpack(">I",digest[offset:offset+4])[0]&0x7FFFFFFF
    return str(code%(10**digits)).zfill(digits)
def totp(base32_secret,at_time,period=30,digits=6):
    padded=base32_secret.upper().replace(" ","")
    padded+="="*(-len(padded)%8)
    return _hotp(base64.b32decode(padded),int(at_time//period),digits)
def verify_totp(base32_secret,code,at_time,window=1):
    return any(hmac.compare_digest(totp(base32_secret,at_time+offset*30),str(code).zfill(6))
               for offset in range(-window,window+1))
