"""Transformer Loading - original, stdlib only."""
def loading_pct(load_kva,rated_kva): return round(load_kva/rated_kva*100,1)
def status(p): return 'overloaded' if p>100 else 'high' if p>80 else 'normal'
