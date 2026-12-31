# 138 - Chiller COP / IPLV Calculator

COP, EER and kW/TR from cooling output and power input; efficiency rating.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from chiller_cop_calculator import *  # see chiller_cop_calculator.py for the function signature
print(chiller_cop(350, 62))
```

Or run the built-in demo:

```bash
python3 chiller_cop_calculator.py
```

## Example

`chiller_cop(350, 62)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_chiller_cop_calculator -v
```
