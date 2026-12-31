"""Tender EMD & Security Deposit Calculator (programme 161, code-for-maniacs).

EMD (with MSME exemption), performance security and retention from contract value.
Stdlib only. Run directly for a demo:  python3 tender_emd_calculator.py
"""
import math


def emd(contract_value, emd_percent=2, msme=False, performance_percent=5, retention_percent=5):
    if contract_value <= 0 or min(emd_percent, performance_percent, retention_percent) < 0: raise ValueError("invalid input")
    return {"emd": 0 if msme else round(contract_value*emd_percent/100,2),
            "emd_exempt": msme,
            "performance_security": round(contract_value*performance_percent/100,2),
            "retention_money": round(contract_value*retention_percent/100,2)}


if __name__ == "__main__":
    print(emd(4500000))
