"""Fault level from transformer kVA and impedance %."""
import math
def fault_current(kva,impedance_pct,voltage=415):
    full_load=kva*1000/(math.sqrt(3)*voltage)
    return {"full_load_a":round(full_load,1),"fault_ka":round(full_load/(impedance_pct/100)/1000,2)}
