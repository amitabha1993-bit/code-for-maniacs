def tray_width(cables, spare=0.2):
    """cables: list of (diameter_mm, count). Returns required width mm with spare."""
    if spare < 0: raise ValueError("spare cannot be negative")
    used=sum(d*c for d,c in cables)
    return round(used*(1+spare),1)
def standard_tray(width):
    for s in (50,100,150,200,300,450,600,750,900):
        if width<=s: return s
    raise ValueError("width exceeds 900mm, use multiple trays")
if __name__=="__main__":
    w=tray_width([(25,4),(16,6)]); print(w, standard_tray(w))
