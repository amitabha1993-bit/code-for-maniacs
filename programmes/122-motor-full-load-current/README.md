# 122 - Motor Full Load Current Calculator

FLC from kW/HP, voltage, pf and efficiency, single or three phase.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from motor_full_load_current import *  # see motor_full_load_current.py for the function signature
print(flc(15))
```

Or run the built-in demo:

```bash
python3 motor_full_load_current.py
```

## Example

`flc(15)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_motor_full_load_current -v
```
