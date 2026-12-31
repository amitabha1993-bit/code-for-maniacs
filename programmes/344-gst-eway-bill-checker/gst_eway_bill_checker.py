"""344 GST E-Way Bill Requirement Checker.

Illustrative e-way bill check: required above Rs.50,000 consignment value; validity estimated at 1 day per 200 km (rounded up).

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
import math
def eway_bill(consignment_value, distance_km, threshold=50000):
    if consignment_value < 0 or distance_km < 0: raise ValueError("values >= 0")
    required = consignment_value > threshold
    return {"required": required, "value": consignment_value,
            "validity_days": math.ceil(distance_km/200) if required and distance_km else (1 if required else 0)}
