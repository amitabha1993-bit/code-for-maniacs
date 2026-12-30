"""Single rod earthing resistance estimate (Dwight formula)."""
import math
def rod_resistance(soil_ohm_m,length_m=3,diameter_m=0.05):
    return round(soil_ohm_m/(2*math.pi*length_m)*(math.log(8*length_m/diameter_m)-1),2)
def rods_needed(target,soil_ohm_m,**k):
    import math as m; return m.ceil(rod_resistance(soil_ohm_m,**k)/target)
