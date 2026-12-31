# 117 - EV Charger Load Calculator

Added demand and service capacity check for EV chargers with load-management factor.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from ev_charger_load import *  # see ev_charger_load.py for the function signature
print(ev_load([7.4,7.4,22], 80, 120))
```

Or run the built-in demo:

```bash
python3 ev_charger_load.py
```

## Example

`ev_load([7.4,7.4,22], 80, 120)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_ev_charger_load -v
```
