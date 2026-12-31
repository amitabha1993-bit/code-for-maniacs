# 116 - Solar Net Metering Bill Calculator

Net-metered bill: import/export units, banking, fixed charge and duty.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from solar_net_metering_bill import *  # see solar_net_metering_bill.py for the function signature
print(net_meter_bill(600, 450))
```

Or run the built-in demo:

```bash
python3 solar_net_metering_bill.py
```

## Example

`net_meter_bill(600, 450)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_solar_net_metering_bill -v
```
