"""Solar String Sizing Calculator (programme 109, code-for-maniacs).

Max/min modules per string from Voc temperature correction and inverter MPPT window.
Stdlib only. Run directly for a demo:  python3 solar_string_sizing.py
"""
import math


def string_size(module_voc, module_vmp, inv_max_v, mppt_min_v, mppt_max_v, t_min_c=5, t_max_c=65, voc_coeff=-0.0028):
    if min(module_voc, module_vmp, inv_max_v, mppt_min_v, mppt_max_v) <= 0: raise ValueError("positive values required")
    voc_cold = module_voc*(1+voc_coeff*(t_min_c-25))
    vmp_hot = module_vmp*(1+voc_coeff*(t_max_c-25))
    max_n = int(min(inv_max_v/voc_cold, mppt_max_v/module_vmp))
    min_n = math.ceil(mppt_min_v/vmp_hot)
    return {"voc_cold_v": round(voc_cold,2), "vmp_hot_v": round(vmp_hot,2),
            "min_modules": min_n, "max_modules": max_n, "feasible": min_n <= max_n}


if __name__ == "__main__":
    print(string_size(49.5, 41.5, 1000, 200, 800))
