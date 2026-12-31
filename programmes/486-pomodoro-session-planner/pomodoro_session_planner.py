"""Pomodoro planning and a tick-based timer state machine."""
def plan_pomodoros(tasks,work_minutes=25,short_break=5,long_break=15,
                   cycles_before_long=4,start_minute=0):
    schedule=[]; clock=start_minute; session=0
    for task in tasks:
        remaining=task.get("pomodoros",1)
        for _ in range(remaining):
            session+=1
            schedule.append({"type":"work","task":task["name"],"session":session,
                             "start":clock,"end":clock+work_minutes})
            clock+=work_minutes
            is_long=session%cycles_before_long==0
            brk=long_break if is_long else short_break
            schedule.append({"type":"long_break" if is_long else "break",
                             "task":None,"session":session,
                             "start":clock,"end":clock+brk})
            clock+=brk
    if schedule: schedule.pop()  # no trailing break
    total_work=sum(s["end"]-s["start"] for s in schedule if s["type"]=="work")
    return {"schedule":schedule,"total_work_minutes":total_work,
            "finish_minute":schedule[-1]["end"] if schedule else start_minute}
class PomodoroTimer:
    def __init__(self,work=25*60,short_break=5*60,long_break=15*60,cycles=4):
        self.durations={"work":work,"break":short_break,"long_break":long_break}
        self.cycles=cycles; self.phase="work"; self.remaining=work
        self.completed=0; self.running=False
    def start(self): self.running=True
    def pause(self): self.running=False
    def tick(self,seconds=1):
        if not self.running: return self.phase
        self.remaining-=seconds
        while self.remaining<=0:
            if self.phase=="work":
                self.completed+=1
                self.phase="long_break" if self.completed%self.cycles==0 else "break"
            else:
                self.phase="work"
            self.remaining+=self.durations[self.phase]
        return self.phase
if __name__=="__main__":
    print(plan_pomodoros([{"name":"Write","pomodoros":2}]))
