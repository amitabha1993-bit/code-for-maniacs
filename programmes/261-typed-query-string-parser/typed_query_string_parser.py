"""Typed Query String Parser. Parse query strings into typed values (int/float/bool/list) with per-field errors."""
from urllib.parse import parse_qs
def parse_typed(query,spec):
    raw=parse_qs(query,keep_blank_values=True); values={}; errors={}
    for field,typ in spec.items():
        if field not in raw:
            continue
        vals=raw[field]
        try:
            if typ is list: values[field]=vals
            elif typ is bool:
                v=vals[0].lower()
                if v in ("true","1","yes"): values[field]=True
                elif v in ("false","0","no"): values[field]=False
                else: raise ValueError
            elif typ is int: values[field]=int(vals[0])
            elif typ is float: values[field]=float(vals[0])
            else: values[field]=vals[0]
        except ValueError: errors[field]=f"invalid {typ.__name__}: {vals[0]!r}"
    return values,errors
def with_defaults(values,defaults):
    out=dict(defaults); out.update(values); return out
