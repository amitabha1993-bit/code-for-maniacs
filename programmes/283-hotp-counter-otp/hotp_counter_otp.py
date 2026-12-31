"""HOTP Counter Codes. RFC 4226 counter-based codes with look-ahead resynchronisation."""
import base64,hashlib,hmac,struct
def hotp(base32_secret,counter,digits=6):
    if counter<0: raise ValueError("counter must be >= 0")
    padded=base32_secret.upper().replace(" ",""); padded+="="*(-len(padded)%8)
    key=base64.b32decode(padded)
    digest=hmac.new(key,struct.pack(">Q",counter),hashlib.sha1).digest()
    offset=digest[-1]&0x0F
    code=struct.unpack(">I",digest[offset:offset+4])[0]&0x7FFFFFFF
    return str(code%(10**digits)).zfill(digits)
def verify_hotp(base32_secret,code,next_counter,lookahead=5):
    for counter in range(next_counter,next_counter+lookahead+1):
        if hmac.compare_digest(hotp(base32_secret,counter),str(code).zfill(6)):
            return counter+1  # store this as the new next counter
    return None
