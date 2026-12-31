# 120 - EV Fleet Charging Planner

Schedules fleet vehicles across chargers (greedy) and reports finish time and peak load.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from ev_fleet_charging_plan import *  # see ev_fleet_charging_plan.py for the function signature
print(fleet_plan([40,30,50,25], 22, 2))
```

Or run the built-in demo:

```bash
python3 ev_fleet_charging_plan.py
```

## Example

`fleet_plan([40,30,50,25], 22, 2)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_ev_fleet_charging_plan -v
```
