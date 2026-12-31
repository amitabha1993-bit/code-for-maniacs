# 100 - Neutral Current Calculator

Neutral current from unbalanced three-phase currents with phase angles (vector sum).

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from neutral_current_calculator import *  # see neutral_current_calculator.py for the function signature
print(neutral_current(100, 80, 60))
```

Or run the built-in demo:

```bash
python3 neutral_current_calculator.py
```

## Example

`neutral_current(100, 80, 60)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_neutral_current_calculator -v
```
