# 165 - Preventive Maintenance Schedule Planner

Next due dates for assets by interval days from last service date.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from maintenance_schedule_planner import *  # see maintenance_schedule_planner.py for the function signature
print(maintenance_plan([('Transformer','2026-01-01',180),('DG','2026-06-01',90)]))
```

Or run the built-in demo:

```bash
python3 maintenance_schedule_planner.py
```

## Example

`maintenance_plan([('Transformer','2026-01-01',180),('DG','2026-06-01',90)])` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_maintenance_schedule_planner -v
```
