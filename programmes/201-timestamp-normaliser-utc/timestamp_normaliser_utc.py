"""Timestamp normalisation to UTC. Stdlib only."""
from datetime import datetime, timezone, timedelta
def to_utc(text,assume_offset_hours=None):
    if not text: raise ValueError("timestamp required")
    s=str(text).strip().replace("Z","+00:00")
    try: dt=datetime.fromisoformat(s)
    except ValueError as e: raise ValueError(f"bad timestamp {text}") from e
    if dt.tzinfo is None:
        if assume_offset_hours is None: raise ValueError("naive timestamp: pass assume_offset_hours")
        dt=dt.replace(tzinfo=timezone(timedelta(hours=assume_offset_hours)))
    return dt.astimezone(timezone.utc).isoformat().replace("+00:00","Z")
if __name__=="__main__":
    print(to_utc("2026-12-31T17:30:00+05:30"))
