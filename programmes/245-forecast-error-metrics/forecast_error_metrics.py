"""Forecast error metrics. Stdlib only."""
import math, statistics
def metrics(actual,predicted):
    if len(actual)!=len(predicted) or not actual: raise ValueError("equal non-empty required")
    errors=[float(a)-float(p) for a,p in zip(actual,predicted)]
    pct=[abs(e)/abs(float(a))*100 for a,e in zip(actual,errors) if float(a)!=0]
    return {"n":len(errors),"mae":statistics.mean(abs(e) for e in errors),
      "rmse":math.sqrt(statistics.mean(e*e for e in errors)),
      "mape":statistics.mean(pct) if pct else None,
      "bias":statistics.mean(errors)}
if __name__=="__main__":
    print(metrics([100,110,120],[95,115,120]))
