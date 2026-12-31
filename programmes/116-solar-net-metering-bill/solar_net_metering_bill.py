"""Solar Net Metering Bill Calculator (programme 116, code-for-maniacs).

Net-metered bill: import/export units, banking, fixed charge and duty.
Stdlib only. Run directly for a demo:  python3 solar_net_metering_bill.py
"""
import math


def net_meter_bill(import_kwh, export_kwh, rate=7.5, fixed=150, duty_percent=5, banked_kwh=0):
    if min(import_kwh, export_kwh, banked_kwh) < 0 or rate < 0: raise ValueError("invalid input")
    net = import_kwh - export_kwh - banked_kwh
    billed = max(0, net); carried = max(0, -net)
    energy = billed*rate; duty = energy*duty_percent/100
    return {"billed_kwh": round(billed,2), "banked_forward_kwh": round(carried,2),
            "energy_charge": round(energy,2), "total_bill": round(energy+duty+fixed,2)}


if __name__ == "__main__":
    print(net_meter_bill(600, 450))
