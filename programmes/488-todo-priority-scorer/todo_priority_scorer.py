"""Rank tasks by urgency, importance, effort and age (Eisenhower-aware)."""
from datetime import date
def score_task(task,today=None):
    today=today or date.today()
    importance=task.get("importance",3)          # 1-5
    effort=task.get("effort_hours",1)
    score=importance*10
    due=task.get("due")
    if due:
        days=(due-today).days
        if days<0: score+=50+min(30,-days*3)
        elif days==0: score+=40
        elif days<=2: score+=30
        elif days<=7: score+=15
        else: score+=5
    if task.get("blocking"): score+=15
    if effort<=0.5: score+=8      # quick win
    elif effort>=8: score-=5
    age=(today-task["created"]).days if task.get("created") else 0
    score+=min(10,age)
    quadrant=("do" if importance>=4 and (not due or (due-today).days<=2) else
              "schedule" if importance>=4 else
              "delegate" if due and (due-today).days<=2 else "later")
    return {"name":task["name"],"score":score,"quadrant":quadrant}
def rank_tasks(tasks,today=None):
    return sorted((score_task(t,today) for t in tasks),key=lambda r:-r["score"])
if __name__=="__main__":
    print(rank_tasks([{"name":"File taxes","importance":5,"due":date(2027,1,2)},
                      {"name":"Organise desk","importance":1}],today=date(2027,1,1)))
