"""Detect error-rate spikes in timestamped log lines."""
import re
from collections import Counter, defaultdict
LINE=re.compile(r"(?P<date>\d{4}-\d{2}-\d{2})[ T](?P<time>\d{2}):(?P<min>\d{2}):\d{2}\s+(?P<level>DEBUG|INFO|WARN|WARNING|ERROR|CRITICAL)\s+(?P<msg>.*)")
def parse_log_line(line):
    m=LINE.search(line)
    if not m: return None
    return {"date":m.group("date"),"hour":int(m.group("time")),
            "minute":int(m.group("min")),"level":m.group("level"),
            "message":m.group("msg")}
def error_rate_by_hour(lines):
    totals=Counter(); errors=Counter()
    for line in lines:
        parsed=parse_log_line(line)
        if not parsed: continue
        key=(parsed["date"],parsed["hour"]); totals[key]+=1
        if parsed["level"] in ("ERROR","CRITICAL"): errors[key]+=1
    return {k:{"total":totals[k],"errors":errors[k],
               "rate":round(errors[k]/totals[k],4)} for k in sorted(totals)}
def detect_error_spikes(lines,rate_threshold=0.2,min_errors=3):
    spikes=[]
    for (day,hour),stats in error_rate_by_hour(lines).items():
        if stats["rate"]>=rate_threshold and stats["errors"]>=min_errors:
            spikes.append({"date":day,"hour":hour,**stats})
    return spikes
def top_error_messages(lines,n=5):
    counter=Counter()
    for line in lines:
        parsed=parse_log_line(line)
        if parsed and parsed["level"] in ("ERROR","CRITICAL"):
            normalised=re.sub(r"\d+","#",parsed["message"])
            counter[normalised]+=1
    return counter.most_common(n)
if __name__=="__main__":
    lines=["2027-01-01 10:00:01 INFO ok","2027-01-01 10:01:01 ERROR db down"]
    print(error_rate_by_hour(lines))
