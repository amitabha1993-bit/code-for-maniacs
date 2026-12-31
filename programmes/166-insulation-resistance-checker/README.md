# 166 - Insulation Resistance Checker

IR acceptance: minimum Megger value by kV rating, temperature correction to 40C, PI ratio.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from insulation_resistance_checker import *  # see insulation_resistance_checker.py for the function signature
print(ir_check(120, ir_1min=80, ir_10min=210))
```

Or run the built-in demo:

```bash
python3 insulation_resistance_checker.py
```

## Example

`ir_check(120, ir_1min=80, ir_10min=210)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_insulation_resistance_checker -v
```
