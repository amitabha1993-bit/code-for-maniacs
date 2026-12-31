# 153 - Maximum Demand & Billing Demand

Billing demand = max(recorded MD, contract-demand % floor) and MD charges with excess penalty.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from maximum_demand_metering import *  # see maximum_demand_metering.py for the function signature
print(billing_demand(420, 500))
```

Or run the built-in demo:

```bash
python3 maximum_demand_metering.py
```

## Example

`billing_demand(420, 500)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_maximum_demand_metering -v
```
