# 126 - Motor Slip & Synchronous Speed

Synchronous speed from poles/frequency, slip %, actual rotor speed and rotor frequency.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from motor_slip_speed import *  # see motor_slip_speed.py for the function signature
print(slip(4, rotor_rpm=1440))
```

Or run the built-in demo:

```bash
python3 motor_slip_speed.py
```

## Example

`slip(4, rotor_rpm=1440)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_motor_slip_speed -v
```
