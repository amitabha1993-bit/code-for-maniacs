"""Which AMC/service visits are due in the next N days."""
from datetime import date,timedelta
def due(clients,today,days=30):
    out=[]
    for c in clients:
        nxt=c["last_service"]+timedelta(days=c.get("interval_days",90))
        if today<=nxt<=today+timedelta(days=days):
            out.append({"client":c["name"],"due_date":nxt.isoformat()})
    return sorted(out,key=lambda x:x["due_date"])
