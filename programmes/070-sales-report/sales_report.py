"""Daily/weekly sales summary from order rows."""
from collections import defaultdict
def report(orders):
    by_day=defaultdict(float); by_item=defaultdict(float)
    for o in orders:
        by_day[o["date"]]+=o["amount"]; by_item[o["item"]]+=o["amount"]
    return {"total":round(sum(by_day.values()),2),
            "by_day":{k:round(v,2) for k,v in sorted(by_day.items())},
            "top_item":max(by_item,key=by_item.get) if by_item else None}
