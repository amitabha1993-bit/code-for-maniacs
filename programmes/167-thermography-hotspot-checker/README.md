# 167 - Thermography Hotspot Checker

Delta-T severity classification for electrical thermography (NETA style).

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from thermography_hotspot_checker import *  # see thermography_hotspot_checker.py for the function signature
print(hotspot(78, 52))
```

Or run the built-in demo:

```bash
python3 thermography_hotspot_checker.py
```

## Example

`hotspot(78, 52)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_thermography_hotspot_checker -v
```
