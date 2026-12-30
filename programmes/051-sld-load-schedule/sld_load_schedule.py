"""Load schedule for an SLD: connected load, demand load, current."""
import math
def schedule(loads,voltage=415,pf=0.85,demand=0.8):
    kw=sum(l["kw"] for l in loads); demand_kw=round(kw*demand,2)
    amps=round(demand_kw*1000/(math.sqrt(3)*voltage*pf),2)
    return {"connected_kw":round(kw,2),"demand_kw":demand_kw,"current_a":amps}
