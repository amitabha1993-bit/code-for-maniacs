"""TLS Certificate Expiry Checker. Given certificate dates and SANs, report expiry status and hostname match."""
from datetime import datetime,timezone
def _parse(value):
    if isinstance(value,datetime): return value if value.tzinfo else value.replace(tzinfo=timezone.utc)
    return datetime.fromisoformat(str(value).replace("Z","+00:00"))
def cert_status(not_before,not_after,now,renew_within_days=30):
    start,end,current=_parse(not_before),_parse(not_after),_parse(now)
    days_left=(end-current).days
    if current<start: status="not_yet_valid"
    elif current>end: status="expired"
    elif days_left<=renew_within_days: status="renew_soon"
    else: status="ok"
    return {"status":status,"days_left":days_left,"renew":status in ("expired","renew_soon")}
def hostname_matches(hostname,sans):
    host=hostname.lower().rstrip(".")
    for san in sans:
        pattern=san.lower().rstrip(".")
        if pattern.startswith("*."):
            suffix=pattern[1:]
            if host.endswith(suffix) and host.count(".")==pattern.count("."):
                return True
        elif host==pattern: return True
    return False
