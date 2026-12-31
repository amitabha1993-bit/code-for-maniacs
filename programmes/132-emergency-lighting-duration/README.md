# 132 - Emergency Lighting Duration Checker

Battery backup duration for emergency lights and compliance with 1h/3h requirement.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from emergency_lighting_duration import *  # see emergency_lighting_duration.py for the function signature
print(emergency_duration(120, 24))
```

Or run the built-in demo:

```bash
python3 emergency_lighting_duration.py
```

## Example

`emergency_duration(120, 24)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_emergency_lighting_duration -v
```
