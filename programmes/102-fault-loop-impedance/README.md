# 102 - Fault Loop Impedance Checker

Zs = Ze + R1+R2; checks against max Zs for MCB type B/C/D to trip in time.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from fault_loop_impedance import *  # see fault_loop_impedance.py for the function signature
print(check_zs(0.35, 0.45, 32, 'C'))
```

Or run the built-in demo:

```bash
python3 fault_loop_impedance.py
```

## Example

`check_zs(0.35, 0.45, 32, 'C')` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_fault_loop_impedance -v
```
