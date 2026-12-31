"""Detect overlapping events and compute free slots in a day."""
from datetime import datetime,timedelta
def _overlap(a,b):
    return a["start"]<b["end"] and b["start"]<a["end"]
def find_conflicts(events):
    conflicts=[]
    ordered=sorted(events,key=lambda e:e["start"])
    for i in range(len(ordered)):
        for j in range(i+1,len(ordered)):
            if ordered[j]["start"]>=ordered[i]["end"]: break
            if _overlap(ordered[i],ordered[j]):
                overlap=(min(ordered[i]["end"],ordered[j]["end"])
                         -max(ordered[i]["start"],ordered[j]["start"]))
                conflicts.append({"a":ordered[i]["title"],"b":ordered[j]["title"],
                                  "overlap_minutes":int(overlap.total_seconds()//60)})
    return conflicts
def merge_busy(events):
    intervals=sorted((e["start"],e["end"]) for e in events)
    merged=[]
    for start,end in intervals:
        if merged and start<=merged[-1][1]:
            merged[-1]=(merged[-1][0],max(merged[-1][1],end))
        else:
            merged.append((start,end))
    return merged
def free_slots(events,day_start,day_end,min_minutes=30):
    slots=[]; cursor=day_start
    for start,end in merge_busy(events):
        if start>cursor and (start-cursor)>=timedelta(minutes=min_minutes):
            slots.append({"start":cursor,"end":min(start,day_end),
                          "minutes":int((min(start,day_end)-cursor).total_seconds()//60)})
        cursor=max(cursor,end)
        if cursor>=day_end: break
    if cursor<day_end and (day_end-cursor)>=timedelta(minutes=min_minutes):
        slots.append({"start":cursor,"end":day_end,
                      "minutes":int((day_end-cursor).total_seconds()//60)})
    return slots
if __name__=="__main__":
    d=datetime(2027,1,1)
    ev=[{"title":"A","start":d.replace(hour=9),"end":d.replace(hour=10)},
        {"title":"B","start":d.replace(hour=9,minute=30),"end":d.replace(hour=11)}]
    print(find_conflicts(ev))
