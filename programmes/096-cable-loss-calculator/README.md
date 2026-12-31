# 096 - Cable I2R Loss Calculator

Three-phase cable loss (3*I^2*R*L), annual energy loss and cost; compares two conductor sizes.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from cable_loss_calculator import *  # see cable_loss_calculator.py for the function signature
print(cable_loss(100, 80, 35))
```

Or run the built-in demo:

```bash
python3 cable_loss_calculator.py
```

## Example

`cable_loss(100, 80, 35)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_cable_loss_calculator -v
```
