"""Reminder engine with recurrence, snooze and overdue handling."""
from datetime import datetime,timedelta
REPEATS={"daily":timedelta(days=1),"weekly":timedelta(weeks=1),
         "hourly":timedelta(hours=1)}
class ReminderEngine:
    def __init__(self): self.reminders={}; self._next_id=1
    def add(self,title,at,repeat=None,priority="normal"):
        rid=self._next_id; self._next_id+=1
        self.reminders[rid]={"id":rid,"title":title,"at":at,"repeat":repeat,
                             "priority":priority,"done":False,"snoozed_until":None}
        return rid
    def _effective(self,r):
        return r["snoozed_until"] or r["at"]
    def due(self,now):
        return sorted([r for r in self.reminders.values()
                       if not r["done"] and self._effective(r)<=now],
                      key=lambda r:self._effective(r))
    def upcoming(self,now,within_hours=24):
        horizon=now+timedelta(hours=within_hours)
        return sorted([r for r in self.reminders.values()
                       if not r["done"] and now<self._effective(r)<=horizon],
                      key=lambda r:self._effective(r))
    def snooze(self,rid,minutes,now):
        self.reminders[rid]["snoozed_until"]=now+timedelta(minutes=minutes)
        return self.reminders[rid]
    def complete(self,rid,now=None):
        r=self.reminders[rid]
        if r["repeat"] in REPEATS:
            base=r["at"]
            while now and base<=now: base+=REPEATS[r["repeat"]]
            r["at"]=base if now else r["at"]+REPEATS[r["repeat"]]
            r["snoozed_until"]=None
        elif r["repeat"]=="monthly":
            y,m=r["at"].year,r["at"].month+1
            if m>12: y,m=y+1,1
            r["at"]=r["at"].replace(year=y,month=m); r["snoozed_until"]=None
        else:
            r["done"]=True
        return r
if __name__=="__main__":
    e=ReminderEngine(); e.add("Drink water",datetime(2027,1,1,9,0),"daily")
    print([r["title"] for r in e.due(datetime(2027,1,1,10,0))])
