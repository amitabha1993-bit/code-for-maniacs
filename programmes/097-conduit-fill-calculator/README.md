# 097 - Conduit Fill Calculator

Checks conduit fill percentage against 40% limit for >2 wires (NEC-style) and suggests next size.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from conduit_fill_calculator import *  # see conduit_fill_calculator.py for the function signature
print(conduit_fill([6,6,6,6], 25))
```

Or run the built-in demo:

```bash
python3 conduit_fill_calculator.py
```

## Example

`conduit_fill([6,6,6,6], 25)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_conduit_fill_calculator -v
```
