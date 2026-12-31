"""Cron Next Run Calculator. Next run time for 5-field cron expressions with lists, ranges and steps."""
from datetime import datetime,timedelta
def _parse_field(field,low,high):
    values=set()
    for part in field.split(","):
        step=1
        if "/" in part:
            part,step_text=part.split("/",1); step=int(step_text)
        if part=="*": start,end=low,high
        elif "-" in part:
            start_text,end_text=part.split("-",1); start,end=int(start_text),int(end_text)
        else: start=end=int(part)
        if start<low or end>high or step<1: raise ValueError(f"bad cron field {field}")
        values.update(range(start,end+1,step))
    return values
def parse_cron(expression):
    fields=expression.split()
    if len(fields)!=5: raise ValueError("cron needs 5 fields")
    return {"minute":_parse_field(fields[0],0,59),"hour":_parse_field(fields[1],0,23),
            "day":_parse_field(fields[2],1,31),"month":_parse_field(fields[3],1,12),
            "weekday":_parse_field(fields[4],0,7)}
def matches(expression,moment):
    spec=parse_cron(expression)
    cron_weekday=(moment.weekday()+1)%7  # Sunday=0
    day_ok=moment.day in spec["day"]; weekday_ok=cron_weekday in spec["weekday"] or (cron_weekday==0 and 7 in spec["weekday"])
    return (moment.minute in spec["minute"] and moment.hour in spec["hour"]
            and moment.month in spec["month"] and day_ok and weekday_ok)
def next_run(expression,after):
    candidate=after.replace(second=0,microsecond=0)+timedelta(minutes=1)
    for _ in range(366*24*60):
        if matches(expression,candidate): return candidate
        candidate+=timedelta(minutes=1)
    raise ValueError("no run within a year")
