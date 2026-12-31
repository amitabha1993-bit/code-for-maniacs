# 150 - Flicker Severity Checker

Short/long-term flicker (Pst/Plt) from 12 Pst values; checks Plt <= 1 guidance.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from flicker_severity_checker import *  # see flicker_severity_checker.py for the function signature
print(flicker([0.7,0.8,0.9,0.6,0.75,0.85,0.7,0.65,0.8,0.9,0.7,0.6]))
```

Or run the built-in demo:

```bash
python3 flicker_severity_checker.py
```

## Example

`flicker([0.7,0.8,0.9,0.6,0.75,0.85,0.7,0.65,0.8,0.9,0.7,0.6])` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_flicker_severity_checker -v
```
