# 135 - Daylight Factor Estimator

Average daylight factor from window area, transmittance, room area and sky angle (BRE simplified).

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from daylight_factor_estimator import *  # see daylight_factor_estimator.py for the function signature
print(daylight_factor(6, 30))
```

Or run the built-in demo:

```bash
python3 daylight_factor_estimator.py
```

## Example

`daylight_factor(6, 30)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_daylight_factor_estimator -v
```
