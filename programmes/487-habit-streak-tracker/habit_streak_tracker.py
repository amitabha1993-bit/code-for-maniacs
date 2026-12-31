"""Habit streaks, completion rates and weekly summaries."""
from datetime import date,timedelta
class HabitTracker:
    def __init__(self): self.logs={}
    def log(self,habit,day=None):
        day=day or date.today()
        self.logs.setdefault(habit,set()).add(day); return self
    def unlog(self,habit,day):
        self.logs.get(habit,set()).discard(day)
    def current_streak(self,habit,today=None):
        today=today or date.today(); days=self.logs.get(habit,set())
        cursor=today if today in days else today-timedelta(days=1)
        streak=0
        while cursor in days:
            streak+=1; cursor-=timedelta(days=1)
        return streak
    def best_streak(self,habit):
        days=sorted(self.logs.get(habit,set())); best=run=0; prev=None
        for d in days:
            run=run+1 if prev and (d-prev).days==1 else 1
            best=max(best,run); prev=d
        return best
    def completion_rate(self,habit,start,end):
        total=(end-start).days+1
        done=sum(1 for d in self.logs.get(habit,set()) if start<=d<=end)
        return round(done/total,4) if total>0 else 0.0
    def weekly_summary(self,habit,end=None):
        end=end or date.today(); start=end-timedelta(days=6)
        return {"habit":habit,"done":sum(1 for d in self.logs.get(habit,set())
                                         if start<=d<=end),
                "rate":self.completion_rate(habit,start,end),
                "current_streak":self.current_streak(habit,end)}
if __name__=="__main__":
    h=HabitTracker()
    for i in range(5): h.log("read",date(2027,1,1)+timedelta(days=i))
    print(h.current_streak("read",date(2027,1,5)))
