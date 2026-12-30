"""Motor full-load current, starter type and overload range."""
import math
def size_motor(hp,voltage=415,pf=0.85,eff=0.9):
    kw=hp*0.746; amps=kw*1000/(math.sqrt(3)*voltage*pf*eff)
    starter="DOL" if hp<=10 else ("Star-Delta" if hp<=50 else "VFD/Soft starter")
    return {"kw":round(kw,2),"fla":round(amps,1),"starter":starter,"overload_a":round(amps*1.1,1)}
