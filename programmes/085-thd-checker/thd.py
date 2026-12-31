def thd_percent(harmonics):
    """harmonics: dict order->magnitude, fundamental order 1 required."""
    import math
    if 1 not in harmonics or harmonics[1]<=0: raise ValueError("fundamental needed")
    return round(math.sqrt(sum(v*v for k,v in harmonics.items() if k>1))/harmonics[1]*100,2)
def verdict(thd, limit=5.0): return "PASS" if thd<=limit else "FAIL - filter study needed"
if __name__=="__main__":
    t=thd_percent({1:100,5:4,7:3}); print(t, verdict(t))
