# 140 - Ventilation ACH Calculator

Fresh-air requirement by air changes per hour and per-person rate; fan size.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from ventilation_ach_calculator import *  # see ventilation_ach_calculator.py for the function signature
print(ventilation(180, ach=6, occupants=20))
```

Or run the built-in demo:

```bash
python3 ventilation_ach_calculator.py
```

## Example

`ventilation(180, ach=6, occupants=20)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_ventilation_ach_calculator -v
```
