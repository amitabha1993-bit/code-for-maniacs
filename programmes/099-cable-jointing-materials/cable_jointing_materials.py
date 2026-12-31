"""Cable Jointing Materials Estimator (programme 099, code-for-maniacs).

Estimates lugs, ferrules, tape, heat-shrink and compound for a cable termination job.
Stdlib only. Run directly for a demo:  python3 cable_jointing_materials.py
"""
import math


def jointing_materials(cores, joints, size_mm2):
    if min(cores, joints, size_mm2) <= 0: raise ValueError("positive values required")
    lugs = cores*joints
    return {"lugs": lugs, "ferrules": lugs, "heat_shrink_sleeves": cores*joints,
            "pvc_tape_rolls": math.ceil(joints*0.5), "jointing_compound_kg": round(joints*0.25,2),
            "cable_ties": joints*10, "lug_size_mm2": size_mm2}


if __name__ == "__main__":
    print(jointing_materials(4, 6, 35))
