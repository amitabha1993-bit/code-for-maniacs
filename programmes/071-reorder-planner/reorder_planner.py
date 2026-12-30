"""What to reorder, how much, before stock runs out."""
import math
def plan(items):
    out=[]
    for i in items:
        daily=i["monthly_sale"]/30; days_left=i["stock"]/daily if daily else 999
        if days_left<=i.get("lead_days",7):
            qty=math.ceil(daily*30-i["stock"])
            out.append({"item":i["name"],"days_left":round(days_left,1),"order_qty":max(qty,0)})
    return out
