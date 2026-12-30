"""kVAr needed to improve power factor to target."""
import math
def kvar(load_kw,pf_now,pf_target=0.98):
    return round(load_kw*(math.tan(math.acos(pf_now))-math.tan(math.acos(pf_target))),1)
def steps(total_kvar,step=10):
    import math as m; return m.ceil(total_kvar/step)
