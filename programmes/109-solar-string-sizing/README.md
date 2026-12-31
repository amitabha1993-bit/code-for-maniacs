# 109 - Solar String Sizing Calculator

Max/min modules per string from Voc temperature correction and inverter MPPT window.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from solar_string_sizing import *  # see solar_string_sizing.py for the function signature
print(string_size(49.5, 41.5, 1000, 200, 800))
```

Or run the built-in demo:

```bash
python3 solar_string_sizing.py
```

## Example

`string_size(49.5, 41.5, 1000, 200, 800)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_solar_string_sizing -v
```
