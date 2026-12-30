"""DG kVA sizing from load kW, pf and safety margin."""
def dg_size(load_kw,pf=0.8,margin=1.25):
    kva=load_kw/pf*margin
    standard=[15,20,25,30,40,50,62.5,75,100,125,160,200,250,320,400,500]
    pick=next((s for s in standard if s>=kva),None)
    return {"required_kva":round(kva,1),"standard_kva":pick}
