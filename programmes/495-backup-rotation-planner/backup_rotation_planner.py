"""Grandfather-father-son backup rotation planning."""
from datetime import datetime
def plan_rotation(backups,keep_daily=7,keep_weekly=4,keep_monthly=6):
    """backups: [{name, created: datetime}] newest first or any order."""
    ordered=sorted(backups,key=lambda b:b["created"],reverse=True)
    keep={}; seen_days=set(); seen_weeks=set(); seen_months=set()
    for b in ordered:
        day=b["created"].date()
        week=(day.isocalendar()[0],day.isocalendar()[1])
        month=(day.year,day.month)
        reasons=[]
        if day not in seen_days and len(seen_days)<keep_daily:
            reasons.append("daily"); seen_days.add(day)
        if week not in seen_weeks and len(seen_weeks)<keep_weekly:
            reasons.append("weekly"); seen_weeks.add(week)
        if month not in seen_months and len(seen_months)<keep_monthly:
            reasons.append("monthly"); seen_months.add(month)
        keep[b["name"]]={"action":"keep" if reasons else "delete","reasons":reasons}
    return keep
def rotation_summary(plan):
    return {"keep":sum(1 for v in plan.values() if v["action"]=="keep"),
            "delete":sum(1 for v in plan.values() if v["action"]=="delete")}
if __name__=="__main__":
    from datetime import timedelta
    base=datetime(2027,1,31)
    backups=[{"name":f"b{i}","created":base-timedelta(days=i)} for i in range(60)]
    print(rotation_summary(plan_rotation(backups)))
