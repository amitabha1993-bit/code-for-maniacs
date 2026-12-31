# 149 - Voltage Sag / Swell Classifier

Classifies retained voltage and duration (ITIC/SEMI style bands) for PQ events.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from power_quality_sag_swell import *  # see power_quality_sag_swell.py for the function signature
print(sag_swell(65, 0.2))
```

Or run the built-in demo:

```bash
python3 power_quality_sag_swell.py
```

## Example

`sag_swell(65, 0.2)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_power_quality_sag_swell -v
```
