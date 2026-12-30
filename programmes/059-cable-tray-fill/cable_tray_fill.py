"""Cable tray fill % and whether a bigger tray is needed."""
import math
def tray_fill(cables,tray_width_mm,tray_depth_mm=50,limit_pct=40):
    cable_area=sum(math.pi*(d/2)**2*q for d,q in cables)
    tray_area=tray_width_mm*tray_depth_mm; pct=round(cable_area/tray_area*100,1)
    return {"fill_pct":pct,"ok":pct<=limit_pct}
