# 103 - RCD Trip Checker

Checks RCD rating vs earth electrode resistance: RA x I-delta-n <= 50 V touch voltage rule.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from rcd_trip_checker import *  # see rcd_trip_checker.py for the function signature
print(check_rcd(30, 120))
```

Or run the built-in demo:

```bash
python3 rcd_trip_checker.py
```

## Example

`check_rcd(30, 120)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_rcd_trip_checker -v
```
