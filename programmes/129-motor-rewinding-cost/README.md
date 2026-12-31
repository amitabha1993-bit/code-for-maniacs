# 129 - Motor Rewinding vs Replace Decision

Compares rewinding cost + efficiency loss vs new motor cost over remaining life.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from motor_rewinding_cost import *  # see motor_rewinding_cost.py for the function signature
print(rewind_decision(18000, 65000, 22))
```

Or run the built-in demo:

```bash
python3 motor_rewinding_cost.py
```

## Example

`rewind_decision(18000, 65000, 22)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_motor_rewinding_cost -v
```
