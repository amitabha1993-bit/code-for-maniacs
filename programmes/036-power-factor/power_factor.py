"""Power Factor Calculator - original, stdlib only."""
import math
def power_factor(kw,kva): return round(kw/kva,3)
def kvar(kw,pf): return round(kw*math.tan(math.acos(pf)),2)
