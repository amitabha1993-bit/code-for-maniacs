"""Messy numeric string parsing. Stdlib only."""
import re
def parse_number(raw):
    if isinstance(raw,(int,float)): return float(raw)
    if raw is None: raise ValueError("value required")
    s=str(raw).strip()
    if not s: raise ValueError("empty value")
    negative=s.startswith("(") and s.endswith(")")
    s=s.strip("()")
    s=re.sub(r"[₹$€£,\s]","",s)
    if s.endswith("%"): s=s[:-1]
    try: v=float(s)
    except ValueError as e: raise ValueError(f"not numeric: {raw}") from e
    return -abs(v) if negative else v
if __name__=="__main__":
    print([parse_number(x) for x in ["₹1,250.50","(300)","12%"]])
