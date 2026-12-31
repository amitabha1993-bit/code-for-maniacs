"""Request Validation Engine. Pydantic-style field validation: types, required, ranges, lengths and choices with collected errors."""
def validate(data,schema):
    if not isinstance(data,dict): return {},{"_body":"must be an object"}
    cleaned={}; errors={}
    for field,rule in schema.items():
        if field not in data or data[field] is None:
            if rule.get("required",True): errors[field]="is required"
            elif "default" in rule: cleaned[field]=rule["default"]
            continue
        value=data[field]; typ=rule.get("type",str)
        if typ is bool and not isinstance(value,bool): errors[field]="must be bool"; continue
        if typ is int and (isinstance(value,bool) or not isinstance(value,int)): errors[field]="must be int"; continue
        if typ is str and not isinstance(value,str): errors[field]="must be str"; continue
        if typ is float and (isinstance(value,bool) or not isinstance(value,(int,float))): errors[field]="must be number"; continue
        if typ is float: value=float(value)
        if "choices" in rule and value not in rule["choices"]: errors[field]=f"must be one of {rule['choices']}"; continue
        if "min" in rule and value<rule["min"]: errors[field]=f"must be >= {rule['min']}"; continue
        if "max" in rule and value>rule["max"]: errors[field]=f"must be <= {rule['max']}"; continue
        if "min_length" in rule and len(value)<rule["min_length"]: errors[field]="too short"; continue
        if "max_length" in rule and len(value)>rule["max_length"]: errors[field]="too long"; continue
        cleaned[field]=value.strip() if isinstance(value,str) and rule.get("strip") else value
    for field in data:
        if field not in schema: errors[field]="unknown field"
    return cleaned,errors
