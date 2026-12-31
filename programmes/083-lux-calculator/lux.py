def fixtures_needed(area_m2, lux, lumens_per_fixture, uf=0.7, mf=0.8):
    if min(area_m2,lux,lumens_per_fixture,uf,mf)<=0: raise ValueError("positive only")
    import math; return math.ceil(area_m2*lux/(lumens_per_fixture*uf*mf))
def achieved_lux(n, lumens, area, uf=0.7, mf=0.8):
    return round(n*lumens*uf*mf/area,1)
if __name__=="__main__":
    print(fixtures_needed(50,300,4000))
