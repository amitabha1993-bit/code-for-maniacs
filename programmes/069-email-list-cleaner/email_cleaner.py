"""Clean a mailing list: valid, deduped, role accounts flagged."""
import re
ROLE={"info","sales","support","admin","noreply","no-reply"}
def clean(emails):
    seen=set(); good=[]; bad=[]; role=[]
    for e in emails:
        e=e.strip().lower()
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+",e): bad.append(e); continue
        if e in seen: continue
        seen.add(e)
        (role if e.split("@")[0] in ROLE else good).append(e)
    return {"good":good,"role":role,"bad":bad}
