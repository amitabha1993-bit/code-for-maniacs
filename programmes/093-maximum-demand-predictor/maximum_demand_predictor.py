"""Maximum Demand Predictor (programme 093, code-for-maniacs).

Predicts MD from interval kW readings: highest 30-min block average, load factor and MD charge.
Stdlib only. Run directly for a demo:  python3 maximum_demand_predictor.py
"""
import math


def predict_md(readings_kw, interval_minutes=15, rate_per_kva=350, pf=0.95):
    if len(readings_kw) < 2 or interval_minutes <= 0 or not 0 < pf <= 1: raise ValueError("invalid input")
    if any(v < 0 for v in readings_kw): raise ValueError("negative reading")
    block = max(1, round(30/interval_minutes))
    blocks = [sum(readings_kw[i:i+block])/block for i in range(0, len(readings_kw)-block+1)]
    md_kw = max(blocks); avg = sum(readings_kw)/len(readings_kw)
    md_kva = md_kw/pf
    return {"md_kw": round(md_kw,3), "md_kva": round(md_kva,3), "avg_kw": round(avg,3),
            "load_factor": round(avg/md_kw,4) if md_kw else 0,
            "md_charge": round(md_kva*rate_per_kva,2)}


if __name__ == "__main__":
    print(predict_md([80,90,120,110,95,85]))
