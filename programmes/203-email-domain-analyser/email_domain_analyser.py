"""Email domain analysis. Stdlib only."""
import re
from collections import Counter
PAT=re.compile(r"^[^@\s]+@([^@\s]+\.[^@\s]+)$")
def analyse(emails):
    domains=Counter(); invalid=[]
    for e in emails:
        m=PAT.match(str(e).strip().lower())
        if m: domains[m.group(1)]+=1
        else: invalid.append(e)
    return {"total":len(emails),"valid":sum(domains.values()),"invalid":invalid,
            "domains":dict(domains.most_common()),
            "top_domain":domains.most_common(1)[0][0] if domains else None}
if __name__=="__main__":
    print(analyse(["a@gmail.com","b@gmail.com","bad","c@yahoo.in"]))
