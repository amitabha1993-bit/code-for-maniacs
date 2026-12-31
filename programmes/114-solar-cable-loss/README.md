# 114 - Solar DC Cable Loss Calculator

DC cable voltage drop and loss percent for a PV string run; checks 2% guidance.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from solar_cable_loss import *  # see solar_cable_loss.py for the function signature
print(dc_cable_loss(13, 30, 4, 600))
```

Or run the built-in demo:

```bash
python3 solar_cable_loss.py
```

## Example

`dc_cable_loss(13, 30, 4, 600)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_solar_cable_loss -v
```
