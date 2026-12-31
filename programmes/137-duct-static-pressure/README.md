# 137 - Duct Static Pressure Estimator

Duct pressure drop from friction rate and equivalent length, fan power estimate.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from duct_static_pressure import *  # see duct_static_pressure.py for the function signature
print(duct_pressure(40, 25))
```

Or run the built-in demo:

```bash
python3 duct_static_pressure.py
```

## Example

`duct_pressure(40, 25)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_duct_static_pressure -v
```
