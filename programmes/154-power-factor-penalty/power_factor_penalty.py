"""Power Factor Penalty / Incentive (programme 154, code-for-maniacs).

PF penalty or incentive on energy charges from average PF vs 0.95 benchmark slabs.
Stdlib only. Run directly for a demo:  python3 power_factor_penalty.py
"""
import math


def pf_penalty(avg_pf, energy_charge, benchmark=0.95):
    if not 0 < avg_pf <= 1 or energy_charge < 0: raise ValueError("invalid input")
    if avg_pf >= benchmark:
        pct = min(3.0, (avg_pf-benchmark)*100*0.5)  # incentive up to 3%
        kind = "incentive"
    else:
        pct = min(15.0, (benchmark-avg_pf)*100*1.0)
        kind = "penalty"
    amount = energy_charge*pct/100
    return {"type": kind, "percent": round(pct,2), "amount": round(amount,2),
            "net_charge": round(energy_charge-amount if kind=="incentive" else energy_charge+amount,2)}


if __name__ == "__main__":
    print(pf_penalty(0.88, 250000))
