# 170 - AMC Cost Estimator

Annual maintenance contract price from equipment list, visit frequency and spares cover.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from amc_cost_estimator import *  # see amc_cost_estimator.py for the function signature
print(amc_cost([('AC 1.5TR',10,3500),('DG 125kVA',1,45000)]))
```

Or run the built-in demo:

```bash
python3 amc_cost_estimator.py
```

## Example

`amc_cost([('AC 1.5TR',10,3500),('DG 125kVA',1,45000)])` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_amc_cost_estimator -v
```
