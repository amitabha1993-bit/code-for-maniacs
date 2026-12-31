"""HTTP Header Parser. Parse raw header blocks case-insensitively, keeping duplicates, rejecting malformed lines."""
class Headers:
    def __init__(self): self._items=[]
    def add(self,name,value): self._items.append((name.strip().lower(),value.strip()))
    def get(self,name,default=None):
        vals=self.get_all(name); return vals[0] if vals else default
    def get_all(self,name): return [v for k,v in self._items if k==name.lower()]
    def __contains__(self,name): return any(k==name.lower() for k,_ in self._items)
    def to_dict(self): return {k:self.get(k) for k,_ in self._items}
def parse_headers(raw):
    headers=Headers(); last=None
    for line in raw.replace("\r\n","\n").split("\n"):
        if not line.strip(): continue
        if line[0] in " \t" and last:  # folded continuation
            name,value=headers._items[-1]; headers._items[-1]=(name,value+" "+line.strip()); continue
        if ":" not in line: raise ValueError(f"malformed header line: {line!r}")
        name,value=line.split(":",1)
        if not name.strip(): raise ValueError("empty header name")
        headers.add(name,value); last=name
    return headers
