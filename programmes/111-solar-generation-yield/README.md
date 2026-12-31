# 111 - Solar Generation Yield Estimator

Daily/monthly/annual generation from kWp, peak sun hours and performance ratio.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from solar_generation_yield import *  # see solar_generation_yield.py for the function signature
print(generation(5))
```

Or run the built-in demo:

```bash
python3 solar_generation_yield.py
```

## Example

`generation(5)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_solar_generation_yield -v
```
