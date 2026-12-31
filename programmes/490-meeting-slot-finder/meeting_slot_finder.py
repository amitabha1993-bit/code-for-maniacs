"""Find common free meeting slots across several calendars."""
from datetime import datetime,timedelta,time
def _busy_intervals(calendars):
    intervals=[]
    for events in calendars:
        for e in events: intervals.append((e["start"],e["end"]))
    intervals.sort(); merged=[]
    for s,e in intervals:
        if merged and s<=merged[-1][1]:
            merged[-1]=(merged[-1][0],max(merged[-1][1],e))
        else: merged.append((s,e))
    return merged
def find_slots(calendars,duration_minutes,window_start,window_end,
               work_start=time(9,0),work_end=time(17,0),step_minutes=15,
               weekdays_only=True,limit=10):
    busy=_busy_intervals(calendars); slots=[]
    cursor=window_start
    step=timedelta(minutes=step_minutes); duration=timedelta(minutes=duration_minutes)
    while cursor+duration<=window_end and len(slots)<limit:
        end=cursor+duration
        in_hours=(cursor.time()>=work_start and end.time()<=work_end
                  and cursor.date()==end.date())
        weekday_ok=not weekdays_only or cursor.weekday()<5
        clash=any(cursor<be and bs<end for bs,be in busy)
        if in_hours and weekday_ok and not clash:
            slots.append({"start":cursor,"end":end})
            cursor=end
        else:
            cursor+=step
    return slots
if __name__=="__main__":
    mon=datetime(2027,1,4,9,0)
    cal=[[{"start":mon,"end":mon.replace(hour=10)}]]
    print(find_slots(cal,60,mon,mon.replace(hour=17)))
