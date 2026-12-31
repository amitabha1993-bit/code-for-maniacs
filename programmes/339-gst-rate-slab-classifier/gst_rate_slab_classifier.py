"""339 GST Rate Slab Classifier.

Validates a rate against the illustrative GST slab set {0,5,12,18,28}% and labels the band; suggests the nearest valid slab for invalid input.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
SLABS = (0, 5, 12, 18, 28)  # illustrative slab set
def gst_slab_info(rate_pct):
    nearest = min(SLABS, key=lambda s: abs(s - rate_pct))
    band = {0:"exempt/nil",5:"reduced",12:"standard-low",18:"standard",28:"demerit/high"}.get(rate_pct, "invalid")
    return {"rate_pct": rate_pct, "valid": rate_pct in SLABS, "band": band, "nearest_slab": nearest}
