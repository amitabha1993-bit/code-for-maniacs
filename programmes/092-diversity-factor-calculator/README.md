# 092 - Diversity Factor Calculator

Diversity factor = sum of individual max demands / coincident max demand; also returns coincidence factor.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from diversity_factor_calculator import *  # see diversity_factor_calculator.py for the function signature
print(diversity([50,40,30], 90))
```

Or run the built-in demo:

```bash
python3 diversity_factor_calculator.py
```

## Example

`diversity([50,40,30], 90)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_diversity_factor_calculator -v
```
