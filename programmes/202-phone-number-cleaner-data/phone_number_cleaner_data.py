"""Phone cleaning for datasets. Stdlib only."""
import re
def clean_phone(raw):
    if raw is None: raise ValueError("phone required")
    digits=re.sub(r"\D","",str(raw))
    if digits.startswith("0091"): digits=digits[4:]
    elif len(digits)==12 and digits.startswith("91"): digits=digits[2:]
    elif len(digits)==11 and digits.startswith("0"): digits=digits[1:]
    if len(digits)!=10 or digits[0] not in "6789":
        raise ValueError(f"invalid Indian mobile: {raw}")
    return "+91"+digits
def clean_many(values):
    ok=[]; errors=[]
    for v in values:
        try: ok.append(clean_phone(v))
        except ValueError: errors.append(v)
    return {"phones":ok,"errors":errors}
if __name__=="__main__":
    print(clean_many(["+91 98765 43210","12345"]))
