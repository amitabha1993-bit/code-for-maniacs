# 154 - Power Factor Penalty / Incentive

PF penalty or incentive on energy charges from average PF vs 0.95 benchmark slabs.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from power_factor_penalty import *  # see power_factor_penalty.py for the function signature
print(pf_penalty(0.88, 250000))
```

Or run the built-in demo:

```bash
python3 power_factor_penalty.py
```

## Example

`pf_penalty(0.88, 250000)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_power_factor_penalty -v
```
