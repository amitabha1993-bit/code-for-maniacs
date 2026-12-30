"""Transformer kVA from demand load with future margin."""
def size(load_kw,pf=0.85,margin=1.25):
    kva=load_kw/pf*margin
    standard=[25,40,63,100,160,200,250,315,400,500,630,750,1000]
    return {"required_kva":round(kva,1),"standard_kva":next((s for s in standard if s>=kva),None)}
