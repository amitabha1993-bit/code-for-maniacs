"""Conduit Fill Calculator (programme 097, code-for-maniacs).

Checks conduit fill percentage against 40% limit for >2 wires (NEC-style) and suggests next size.
Stdlib only. Run directly for a demo:  python3 conduit_fill_calculator.py
"""
import math


CONDUITS = {16:201,20:314,25:491,32:804,40:1257,50:1963,63:3117}  # mm dia -> area mm2 approx
def conduit_fill(wire_diameters_mm, conduit_mm):
    if not wire_diameters_mm or conduit_mm not in CONDUITS: raise ValueError("unknown conduit or no wires")
    if any(d <= 0 for d in wire_diameters_mm): raise ValueError("bad diameter")
    wire_area = sum(math.pi*d*d/4 for d in wire_diameters_mm)
    fill = wire_area/CONDUITS[conduit_mm]*100
    limit = 53 if len(wire_diameters_mm)==1 else 31 if len(wire_diameters_mm)==2 else 40
    suggested = next((s for s in sorted(CONDUITS) if wire_area/CONDUITS[s]*100 <= limit), None)
    return {"wire_area_mm2": round(wire_area,1), "fill_percent": round(fill,1),
            "limit_percent": limit, "ok": fill <= limit, "suggested_conduit_mm": suggested}


if __name__ == "__main__":
    print(conduit_fill([6,6,6,6], 25))
