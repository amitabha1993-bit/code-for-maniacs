"""UPS kVA and battery Ah for a backup time."""
def ups_size(load_kw,backup_min,pf=0.8,battery_v=192,eff=0.9):
    kva=load_kw/pf*1.25; ah=load_kw*1000*(backup_min/60)/(battery_v*eff)
    return {"ups_kva":round(kva,1),"battery_ah":round(ah,1)}
