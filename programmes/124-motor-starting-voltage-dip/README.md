# 124 - Motor Starting Voltage Dip

Voltage dip at bus during DOL/star-delta starting from source kVA and starting kVA.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from motor_starting_voltage_dip import *  # see motor_starting_voltage_dip.py for the function signature
print(voltage_dip(55, 1000, method='star-delta'))
```

Or run the built-in demo:

```bash
python3 motor_starting_voltage_dip.py
```

## Example

`voltage_dip(55, 1000, method='star-delta')` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_motor_starting_voltage_dip -v
```
