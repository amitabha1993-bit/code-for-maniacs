# 107 - Arc Flash Boundary Estimator

Simplified incident-energy estimate (IEEE 1584 style, indicative only) and arc-flash boundary.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from arc_flash_boundary_estimator import *  # see arc_flash_boundary_estimator.py for the function signature
print(arc_flash(25, 0.2))
```

Or run the built-in demo:

```bash
python3 arc_flash_boundary_estimator.py
```

## Example

`arc_flash(25, 0.2)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_arc_flash_boundary_estimator -v
```
