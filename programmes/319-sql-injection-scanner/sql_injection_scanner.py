"""SQL Injection Pattern Scanner. Defensive scanner that scores classic injection patterns in user input."""
import re
RULES=[(r"\bunion\s+(all\s+)?select\b",5,"union select"),
       (r"\bor\s+1\s*=\s*1\b",5,"tautology or 1=1"),
       (r"'\s*or\s+'",4,"quoted or"),
       (r";\s*(drop|delete|update|insert)\b",5,"stacked query"),
       (r"--\s*$|/\*",2,"sql comment"),
       (r"\b(sleep|benchmark|waitfor)\s*\(",4,"time-based probe"),
       (r"\binformation_schema\b",4,"schema probing")]
def scan(value):
    text=str(value); findings=[]; score=0
    for pattern,weight,label in RULES:
        if re.search(pattern,text,re.I|re.M):
            findings.append(label); score+=weight
    level="high" if score>=5 else "medium" if score>=3 else "low" if score else "clean"
    return {"score":score,"level":level,"findings":findings}
def is_suspicious(value,threshold=3): return scan(value)["score"]>=threshold
