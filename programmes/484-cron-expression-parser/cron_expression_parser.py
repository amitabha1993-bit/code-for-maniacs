"""Cron parser: *, lists, ranges, steps; next-run calculation."""
from datetime import datetime,timedelta
def _parse_field(field,lo,hi):
    values=set()
    for part in field.split(","):
        step=1
        if "/" in part:
            part,step_s=part.split("/",1); step=int(step_s)
        if part=="*": start,end=lo,hi
        elif "-" in part:
            a,b=part.split("-",1); start,end=int(a),int(b)
        else:
            start=end=int(part)
        values.update(range(start,end+1,step))
    if not values or min(values)<lo or max(values)>hi:
        raise ValueError(f"field {field} out of range {lo}-{hi}")
    return values
class CronExpression:
    def __init__(self,expr):
        parts=expr.split()
        if len(parts)!=5: raise ValueError("cron needs 5 fields")
        self.expr=expr
        self.minutes=_parse_field(parts[0],0,59)
        self.hours=_parse_field(parts[1],0,23)
        self.days=_parse_field(parts[2],1,31)
        self.months=_parse_field(parts[3],1,12)
        dow=_parse_field(parts[4],0,7)
        self.weekdays={0 if d==7 else d for d in dow}  # 0=Sunday
    def matches(self,dt):
        cron_dow=(dt.weekday()+1)%7
        return (dt.minute in self.minutes and dt.hour in self.hours
                and dt.day in self.days and dt.month in self.months
                and cron_dow in self.weekdays)
    def next_after(self,dt):
        candidate=dt.replace(second=0,microsecond=0)+timedelta(minutes=1)
        for _ in range(366*24*60):
            if candidate.month not in self.months:
                candidate=(candidate.replace(day=1,hour=0,minute=0)
                           +timedelta(days=32)).replace(day=1)
                continue
            if self.matches(candidate): return candidate
            candidate+=timedelta(minutes=1)
        raise ValueError("no run time within a year")
    def next_n(self,dt,n=5):
        out=[]; cur=dt
        for _ in range(n):
            cur=self.next_after(cur); out.append(cur)
        return out
if __name__=="__main__":
    print(CronExpression("30 9 * * 1-5").next_after(datetime(2026,12,31,10,0)))
