# 095 - Cable Derating Calculator

Derates cable ampacity for ambient temperature, grouping and installation method factors.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from cable_derating_calculator import *  # see cable_derating_calculator.py for the function signature
print(derate(100, ambient_c=45, grouping_count=3))
```

Or run the built-in demo:

```bash
python3 cable_derating_calculator.py
```

## Example

`derate(100, ambient_c=45, grouping_count=3)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_cable_derating_calculator -v
```
