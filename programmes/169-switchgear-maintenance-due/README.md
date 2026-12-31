# 169 - Switchgear Maintenance Due Checker

Due status from operations count and months since last maintenance vs limits.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from switchgear_maintenance_due import *  # see switchgear_maintenance_due.py for the function signature
print(maintenance_due(8500, 9))
```

Or run the built-in demo:

```bash
python3 switchgear_maintenance_due.py
```

## Example

`maintenance_due(8500, 9)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_switchgear_maintenance_due -v
```
