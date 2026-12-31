# 119 - EV Charging Cost & Running Cost

Cost per charge, cost per km, and petrol comparison for an EV.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from ev_charging_cost import *  # see ev_charging_cost.py for the function signature
print(ev_cost(40, 9, 300))
```

Or run the built-in demo:

```bash
python3 ev_charging_cost.py
```

## Example

`ev_cost(40, 9, 300)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_ev_charging_cost -v
```
