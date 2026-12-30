"""Number of light fittings for a target lux level."""
import math
def fittings(area_m2,target_lux,lumen_each,utilisation=0.6,maintenance=0.8):
    total_lumen=area_m2*target_lux/(utilisation*maintenance)
    return {"total_lumen":round(total_lumen),"fittings":math.ceil(total_lumen/lumen_each)}
