"""Request ID Tracing. Generate, validate and propagate request ids; sanitise them for logs."""
import re,uuid
VALID=re.compile(r"^[A-Za-z0-9][A-Za-z0-9\-_]{7,127}$")
def new_request_id(): return str(uuid.uuid4())
def is_valid_request_id(value): return bool(value and VALID.match(str(value)))
def resolve_request_id(incoming):
    return incoming if is_valid_request_id(incoming) else new_request_id()
def sanitize_for_log(value,max_length=64):
    cleaned=re.sub(r"[^A-Za-z0-9\-_:.]","_",str(value))
    return cleaned[:max_length]
def propagation_headers(request_id):
    if not is_valid_request_id(request_id): raise ValueError("invalid request id")
    return {"X-Request-ID":request_id}
