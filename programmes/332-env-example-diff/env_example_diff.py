"""Env Example Diff. Compare .env against .env.example: missing, extra, undocumented and empty keys."""
def _keys(text):
    values={}
    for raw in text.splitlines():
        line=raw.strip()
        if not line or line.startswith("#") or "=" not in line: continue
        if line.startswith("export "): line=line[7:].lstrip()
        key,value=line.split("=",1); values[key.strip()]=value.strip()
    return values
def diff_env(actual_text,example_text):
    actual=_keys(actual_text); example=_keys(example_text)
    return {
        "missing":sorted(set(example)-set(actual)),
        "extra_undocumented":sorted(set(actual)-set(example)),
        "empty":sorted(k for k,v in actual.items() if v==""),
        "ok":sorted(k for k in actual if k in example and actual[k]!=""),
    }
def is_complete(actual_text,example_text):
    result=diff_env(actual_text,example_text)
    return not result["missing"] and not result["empty"]
