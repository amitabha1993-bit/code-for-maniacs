# 155 - Time-of-Use Tariff Optimiser

Compares flat vs ToU tariff for a load split and finds shiftable-load saving.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from time_of_use_tariff_optimiser import *  # see time_of_use_tariff_optimiser.py for the function signature
print(tou_compare(4000, 8000, 10.5, 6.5, 8.2))
```

Or run the built-in demo:

```bash
python3 time_of_use_tariff_optimiser.py
```

## Example

`tou_compare(4000, 8000, 10.5, 6.5, 8.2)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_time_of_use_tariff_optimiser -v
```
