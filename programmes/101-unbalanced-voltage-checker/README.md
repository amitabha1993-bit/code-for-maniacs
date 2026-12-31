# 101 - Voltage Unbalance Checker

NEMA voltage unbalance % from three line voltages, with motor derating guidance.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from unbalanced_voltage_checker import *  # see unbalanced_voltage_checker.py for the function signature
print(voltage_unbalance(415, 408, 420))
```

Or run the built-in demo:

```bash
python3 unbalanced_voltage_checker.py
```

## Example

`voltage_unbalance(415, 408, 420)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_unbalanced_voltage_checker -v
```
