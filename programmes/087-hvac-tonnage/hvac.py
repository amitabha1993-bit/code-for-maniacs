def tons(area_sqft, sqft_per_ton=150):
    if area_sqft<=0: raise ValueError("area positive")
    return round(area_sqft/sqft_per_ton,2)
def kw_from_tons(t): return round(t*3.517,2)
if __name__=="__main__":
    t=tons(1200); print(t, kw_from_tons(t))
