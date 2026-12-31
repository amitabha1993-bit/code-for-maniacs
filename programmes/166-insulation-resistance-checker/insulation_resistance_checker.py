"""Insulation Resistance Checker (programme 166, code-for-maniacs).

IR acceptance: minimum Megger value by kV rating, temperature correction to 40C, PI ratio.
Stdlib only. Run directly for a demo:  python3 insulation_resistance_checker.py
"""
import math


def ir_check(measured_mohm, rated_kv=0.415, temp_c=40, ir_1min=None, ir_10min=None):
    if measured_mohm <= 0 or rated_kv <= 0: raise ValueError("positive values required")
    minimum = rated_kv+1  # 1 Mohm per kV + 1 rule of thumb
    corrected = measured_mohm*(0.5**((40-temp_c)/10)) if temp_c != 40 else measured_mohm
    result = {"minimum_mohm": round(minimum,2), "corrected_mohm": round(corrected,2),
              "acceptable": corrected >= minimum}
    if ir_1min and ir_10min:
        pi = ir_10min/ir_1min
        result["polarisation_index"] = round(pi,2)
        result["pi_rating"] = "good" if pi >= 2 else "marginal" if pi >= 1.5 else "poor"
    return result


if __name__ == "__main__":
    print(ir_check(120, ir_1min=80, ir_10min=210))
