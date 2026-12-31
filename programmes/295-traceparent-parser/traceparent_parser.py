"""W3C Traceparent Parser. Parse, validate and build traceparent headers; create child spans."""
import re,secrets
HEX32=re.compile(r"^[0-9a-f]{32}$"); HEX16=re.compile(r"^[0-9a-f]{16}$")
def parse_traceparent(header):
    parts=(header or "").strip().lower().split("-")
    if len(parts)!=4: raise ValueError("traceparent needs 4 parts")
    version,trace_id,span_id,flags=parts
    if version=="ff" or len(version)!=2: raise ValueError("bad version")
    if not HEX32.match(trace_id) or trace_id=="0"*32: raise ValueError("bad trace id")
    if not HEX16.match(span_id) or span_id=="0"*16: raise ValueError("bad span id")
    if not re.match(r"^[0-9a-f]{2}$",flags): raise ValueError("bad flags")
    return {"version":version,"trace_id":trace_id,"span_id":span_id,"sampled":bool(int(flags,16)&1)}
def build_traceparent(trace_id,span_id,sampled=True):
    header=f"00-{trace_id}-{span_id}-{'01' if sampled else '00'}"
    parse_traceparent(header); return header
def child_span(header):
    parsed=parse_traceparent(header)
    return build_traceparent(parsed["trace_id"],secrets.token_hex(8),parsed["sampled"])
def new_trace(sampled=True):
    return build_traceparent(secrets.token_hex(16),secrets.token_hex(8),sampled)
