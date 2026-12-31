# 130 - Lighting Power Density Checker

LPD (W/m2) of a lighting layout vs target, total connected lighting load.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from lighting_power_density import *  # see lighting_power_density.py for the function signature
print(lpd([(20,36),(10,18)], 120))
```

Or run the built-in demo:

```bash
python3 lighting_power_density.py
```

## Example

`lpd([(20,36),(10,18)], 120)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_lighting_power_density -v
```
