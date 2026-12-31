# 118 - EV Charging Time Calculator

Charging time from battery kWh, start/target SoC, charger kW and efficiency (taper above 80%).

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from ev_charging_time import *  # see ev_charging_time.py for the function signature
print(charging_time(60, 20, 80, 7.4))
```

Or run the built-in demo:

```bash
python3 ev_charging_time.py
```

## Example

`charging_time(60, 20, 80, 7.4)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_ev_charging_time -v
```
