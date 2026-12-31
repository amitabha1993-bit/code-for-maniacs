"""Environment Config Validator. Typed env config: required, int/bool/choice/url parsing, defaults, collected errors."""
from urllib.parse import urlsplit
def load_config(env,schema):
    config={}; errors={}
    for name,rule in schema.items():
        raw=env.get(name)
        if raw is None or raw=="":
            if "default" in rule: config[name]=rule["default"]
            elif rule.get("required",True): errors[name]="is required"
            continue
        typ=rule.get("type",str)
        try:
            if typ is bool:
                low=raw.lower()
                if low in ("true","1","yes","on"): value=True
                elif low in ("false","0","no","off"): value=False
                else: raise ValueError("not a boolean")
            elif typ is int: value=int(raw)
            elif typ is float: value=float(raw)
            else: value=raw
        except ValueError as exc:
            errors[name]=str(exc); continue
        if rule.get("url"):
            parts=urlsplit(str(value))
            if parts.scheme not in ("http","https") or not parts.netloc:
                errors[name]="must be an http(s) URL"; continue
        if "choices" in rule and value not in rule["choices"]:
            errors[name]=f"must be one of {rule['choices']}"; continue
        if "min" in rule and value<rule["min"]: errors[name]=f"must be >= {rule['min']}"; continue
        config[name]=value
    return config,errors
