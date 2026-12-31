# 099 - Cable Jointing Materials Estimator

Estimates lugs, ferrules, tape, heat-shrink and compound for a cable termination job.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from cable_jointing_materials import *  # see cable_jointing_materials.py for the function signature
print(jointing_materials(4, 6, 35))
```

Or run the built-in demo:

```bash
python3 cable_jointing_materials.py
```

## Example

`jointing_materials(4, 6, 35)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_cable_jointing_materials -v
```
