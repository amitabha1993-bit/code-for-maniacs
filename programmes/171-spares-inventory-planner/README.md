# 171 - Critical Spares Inventory Planner

Reorder point and safety stock from lead time, usage rate and criticality.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from spares_inventory_planner import *  # see spares_inventory_planner.py for the function signature
print(spares_plan(20, 15, 'critical', current_stock=8))
```

Or run the built-in demo:

```bash
python3 spares_inventory_planner.py
```

## Example

`spares_plan(20, 15, 'critical', current_stock=8)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_spares_inventory_planner -v
```
