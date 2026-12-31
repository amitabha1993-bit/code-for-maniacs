def ups_kva(load_kw, pf=0.9, spare=0.25):
    if load_kw<=0 or not 0<pf<=1: raise ValueError("bad load/pf")
    return round(load_kw/pf*(1+spare),2)
def battery_ah(load_kw, backup_h, dc_v, eff=0.9):
    return round(load_kw*1000*backup_h/(dc_v*eff),1)
if __name__=="__main__":
    print(ups_kva(8), battery_ah(8,1,192))
