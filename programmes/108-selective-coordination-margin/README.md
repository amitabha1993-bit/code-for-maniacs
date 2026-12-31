# 108 - Selective Coordination Margin Checker

Checks upstream/downstream breaker ratio and time margin for selectivity.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from selective_coordination_margin import *  # see selective_coordination_margin.py for the function signature
print(coordination(250, 100, 0.4, 0.1))
```

Or run the built-in demo:

```bash
python3 selective_coordination_margin.py
```

## Example

`coordination(250, 100, 0.4, 0.1)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_selective_coordination_margin -v
```
