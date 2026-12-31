"""Preventive Maintenance Schedule Planner (programme 165, code-for-maniacs).

Next due dates for assets by interval days from last service date.
Stdlib only. Run directly for a demo:  python3 maintenance_schedule_planner.py
"""
import math


from datetime import date, timedelta
def maintenance_plan(assets, today=None):
    """assets: list of (name, last_service_iso, interval_days)."""
    if not assets: raise ValueError("no assets")
    today = today or date.today()
    rows = []
    for name, last_iso, interval in assets:
        if interval <= 0: raise ValueError("interval must be positive")
        due = date.fromisoformat(last_iso)+timedelta(days=interval)
        rows.append({"asset": name, "next_due": due.isoformat(),
                     "days_left": (due-today).days, "overdue": due < today})
    rows.sort(key=lambda r: r["days_left"])
    return {"plan": rows, "overdue_count": sum(1 for r in rows if r["overdue"])}


if __name__ == "__main__":
    print(maintenance_plan([('Transformer','2026-01-01',180),('DG','2026-06-01',90)]))
