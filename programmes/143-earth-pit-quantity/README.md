# 143 - Earth Pit Quantity Estimator

Number of earth pits in parallel to reach target resistance (with utilisation factor).

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from earth_pit_quantity import *  # see earth_pit_quantity.py for the function signature
print(earth_pits(8, target_ohm=1.0))
```

Or run the built-in demo:

```bash
python3 earth_pit_quantity.py
```

## Example

`earth_pits(8, target_ohm=1.0)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_earth_pit_quantity -v
```
