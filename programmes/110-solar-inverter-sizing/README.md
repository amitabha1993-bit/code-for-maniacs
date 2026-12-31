# 110 - Solar Inverter Sizing Calculator

DC/AC ratio check and recommended inverter kW for a given array kWp.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from solar_inverter_sizing import *  # see solar_inverter_sizing.py for the function signature
print(inverter_size(12.5))
```

Or run the built-in demo:

```bash
python3 solar_inverter_sizing.py
```

## Example

`inverter_size(12.5)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_solar_inverter_sizing -v
```
