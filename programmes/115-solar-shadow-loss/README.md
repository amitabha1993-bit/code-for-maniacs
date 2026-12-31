# 115 - Solar Shadow Loss Estimator

Estimates generation loss from shaded fraction, hours shaded and bypass-diode mitigation.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from solar_shadow_loss import *  # see solar_shadow_loss.py for the function signature
print(shadow_loss(7500, 0.2, 0.25))
```

Or run the built-in demo:

```bash
python3 solar_shadow_loss.py
```

## Example

`shadow_loss(7500, 0.2, 0.25)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_solar_shadow_loss -v
```
