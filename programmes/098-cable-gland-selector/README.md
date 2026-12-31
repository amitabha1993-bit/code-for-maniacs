# 098 - Cable Gland Selector

Selects cable gland size from overall cable diameter using a standard gland table.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from cable_gland_selector import *  # see cable_gland_selector.py for the function signature
print(select_gland(19, armoured=True))
```

Or run the built-in demo:

```bash
python3 cable_gland_selector.py
```

## Example

`select_gland(19, armoured=True)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_cable_gland_selector -v
```
