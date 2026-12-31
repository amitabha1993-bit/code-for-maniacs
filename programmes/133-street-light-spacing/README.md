# 133 - Street Light Spacing Calculator

Pole spacing from mounting height and spacing/height ratio; poles per km and load.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from street_light_spacing import *  # see street_light_spacing.py for the function signature
print(street_spacing(9, road_km=2))
```

Or run the built-in demo:

```bash
python3 street_light_spacing.py
```

## Example

`street_spacing(9, road_km=2)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_street_light_spacing -v
```
