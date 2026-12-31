"""JSON Body Guard. Reject oversized, too-deep or too-wide JSON bodies before they reach handlers."""
import json
def _depth(value):
    if isinstance(value,dict): return 1+max([_depth(v) for v in value.values()],default=0)
    if isinstance(value,list): return 1+max([_depth(v) for v in value],default=0)
    return 0
def _walk(value,limits,path="$"):
    errors=[]
    if isinstance(value,dict):
        if len(value)>limits["max_keys"]: errors.append(f"{path}: too many keys")
        for key,item in value.items(): errors+=_walk(item,limits,f"{path}.{key}")
    elif isinstance(value,list):
        if len(value)>limits["max_items"]: errors.append(f"{path}: too many items")
        for index,item in enumerate(value): errors+=_walk(item,limits,f"{path}[{index}]")
    elif isinstance(value,str) and len(value)>limits["max_string"]:
        errors.append(f"{path}: string too long")
    return errors
def parse_json_body(body,max_bytes=100000,max_depth=20,max_keys=100,max_items=1000,max_string=10000):
    if isinstance(body,str): body=body.encode()
    if len(body)>max_bytes: raise ValueError("body too large")
    try: value=json.loads(body)
    except json.JSONDecodeError as exc: raise ValueError(f"invalid JSON: {exc.msg}") from exc
    if _depth(value)>max_depth: raise ValueError("JSON nested too deeply")
    errors=_walk(value,{"max_keys":max_keys,"max_items":max_items,"max_string":max_string})
    if errors: raise ValueError("; ".join(errors[:5]))
    return value
