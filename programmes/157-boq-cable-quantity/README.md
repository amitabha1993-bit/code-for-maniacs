# 157 - BOQ Cable Quantity Estimator

Cable BOQ quantity with wastage, drum lengths and drum count from route lengths.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from boq_cable_quantity import *  # see boq_cable_quantity.py for the function signature
print(cable_boq([120,85,60,140]))
```

Or run the built-in demo:

```bash
python3 boq_cable_quantity.py
```

## Example

`cable_boq([120,85,60,140])` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_boq_cable_quantity -v
```
