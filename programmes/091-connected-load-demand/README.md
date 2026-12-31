# 091 - Connected Load & Demand Calculator

Sums connected loads by category, applies demand factors, returns demand kW/kVA and current.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from connected_load_demand import *  # see connected_load_demand.py for the function signature
print(demand([('Lights',20,40,0.8),('AC',4,1500,0.9)]))
```

Or run the built-in demo:

```bash
python3 connected_load_demand.py
```

## Example

`demand([('Lights',20,40,0.8),('AC',4,1500,0.9)])` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_connected_load_demand -v
```
