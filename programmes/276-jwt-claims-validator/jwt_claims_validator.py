"""JWT Claims Validator. Validate iss/aud/exp/nbf/iat and required claims with clock-skew tolerance."""
def validate_claims(claims,now,issuer=None,audience=None,required=(),skew=60):
    errors=[]
    for name in required:
        if name not in claims: errors.append(f"missing {name}")
    if issuer is not None and claims.get("iss")!=issuer: errors.append("bad issuer")
    if audience is not None:
        aud=claims.get("aud"); auds=aud if isinstance(aud,list) else [aud]
        if audience not in auds: errors.append("bad audience")
    if "exp" in claims and now>claims["exp"]+skew: errors.append("expired")
    if "nbf" in claims and now+skew<claims["nbf"]: errors.append("not yet valid")
    if "iat" in claims and claims["iat"]>now+skew: errors.append("issued in future")
    return errors
def is_valid(claims,**kwargs): return not validate_claims(claims,**kwargs)
