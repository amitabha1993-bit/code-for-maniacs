"""Dotenv File Parser. Parse .env text: export prefix, quotes, comments, escapes and duplicate warnings."""
def parse_dotenv(text):
    values={}; warnings=[]
    for lineno,raw in enumerate(text.splitlines(),1):
        line=raw.strip()
        if not line or line.startswith("#"): continue
        if line.startswith("export "): line=line[7:].lstrip()
        if "=" not in line:
            warnings.append(f"line {lineno}: no '='"); continue
        key,value=line.split("=",1); key=key.strip(); value=value.strip()
        if value.startswith('"') and value.endswith('"') and len(value)>=2:
            value=value[1:-1].replace("\\n","\n").replace("\\t","\t").replace('\\"','"')
        elif value.startswith("'") and value.endswith("'") and len(value)>=2:
            value=value[1:-1]
        else:
            value=value.split(" #",1)[0].strip()
        if key in values: warnings.append(f"line {lineno}: duplicate {key}")
        values[key]=value
    return values,warnings
