"""Voltage Drop Calculator - original, stdlib only."""
def voltage_drop(current_a,length_m,area_mm2,rho=0.0175):
    return round(2*current_a*length_m*rho/area_mm2,3)
