"""Multi-format date parsing. Stdlib only."""
from datetime import datetime
FORMATS=("%Y-%m-%d","%d/%m/%Y","%d-%m-%Y","%d %b %Y","%d %B %Y","%m/%d/%Y","%Y/%m/%d")
def parse_date(text,formats=FORMATS):
    if not text: raise ValueError("date text required")
    s=str(text).strip()
    for f in formats:
        try: return datetime.strptime(s,f).date().isoformat()
        except ValueError: continue
    raise ValueError(f"unrecognised date: {text}")
def parse_many(values):
    ok=[]; errors=[]
    for v in values:
        try: ok.append(parse_date(v))
        except ValueError: errors.append(v)
    return {"dates":ok,"errors":errors}
if __name__=="__main__":
    print(parse_many(["31/12/2026","2026-01-05","bad"]))
