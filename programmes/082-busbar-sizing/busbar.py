def busbar_area(current_a, density=1.2):
    """Copper busbar area mm2 at current density A/mm2 (typical 1.0-1.5)."""
    if current_a<=0 or density<=0: raise ValueError("values must be positive")
    return round(current_a/density,1)
def bar_size(area, thickness=10):
    import math; return math.ceil(area/thickness/5)*5
if __name__=="__main__":
    a=busbar_area(630); print(a, bar_size(a))
