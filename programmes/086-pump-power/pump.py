def pump_kw(flow_m3h, head_m, eff=0.7):
    """Shaft power kW: rho*g*Q*H/eff."""
    if min(flow_m3h,head_m,eff)<=0 or eff>1: raise ValueError("bad input")
    return round(1000*9.81*(flow_m3h/3600)*head_m/eff/1000,2)
def motor_kw(shaft_kw, margin=1.15): return round(shaft_kw*margin,2)
if __name__=="__main__":
    p=pump_kw(50,30); print(p, motor_kw(p))
