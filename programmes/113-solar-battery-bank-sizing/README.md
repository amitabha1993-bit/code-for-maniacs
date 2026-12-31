# 113 - Solar Battery Bank Sizing

Battery Ah and count from daily load, autonomy days, DoD, voltage and efficiency.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from solar_battery_bank_sizing import *  # see solar_battery_bank_sizing.py for the function signature
print(battery_bank(10, autonomy_days=1))
```

Or run the built-in demo:

```bash
python3 solar_battery_bank_sizing.py
```

## Example

`battery_bank(10, autonomy_days=1)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_solar_battery_bank_sizing -v
```
